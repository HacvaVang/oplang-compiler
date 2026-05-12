"""
Code Generator for OPLang programming language.
This module implements a code generator that traverses AST nodes and generates
Java bytecode using the Emitter and Frame classes.
"""

from typing import Any, List, Optional
from ..utils.visitor import ASTVisitor
from ..utils.nodes import *
from .emitter import Emitter, is_void_type, is_int_type, is_string_type, is_bool_type, is_float_type
from .frame import Frame
from .error import IllegalOperandException, IllegalRuntimeException
from .io import IO_SYMBOL_LIST
from .utils import *
from functools import *


class CodeGenerator(ASTVisitor):
    """
    Code generator for OPLang.
    Traverses AST and generates JVM bytecode.
    """
    
    def __init__(self):
        self.current_class = None
        self.emit = None  # Will be initialized per class
        self.globalscope = []
        self.globalframe = Frame('global', PrimitiveType('void'))
        self.parent = None
        self.parentList = {}
        self.instanceField = []
        self.staticField = []


    # ============================================================================
    # Program and Class Declarations
    # ============================================================================
    def subprogram(self, node: "Program", o: Any = None):
        for class_decl in node.class_decls:
            self.globalscope += self.subClass(class_decl, o)


    def subClass(self, node: "ClassDecl", o: Any = None):
         Env = []
         for mem in node.members:
             if isinstance(mem, MethodDecl):
                param_types = [p.param_type for p in mem.params]
                Env += [Symbol(mem.name, FunctionType(param_types,mem.return_type), CName(node.name))]
             elif isinstance(mem, AttributeDecl):
                Env += [Symbol(attr.name, mem.attr_type, CName(node.name)) for attr in mem.attributes]
         return Env


    def visit_program(self, node: "Program", o: Any = None):
        """
        Visit program node - generate code for all classes.
        """
        # Process all class declarations
        self.subprogram(node)
        for class_decl in node.class_decls:
            self.visit(class_decl, o)

    def visit_class_decl(self, node: "ClassDecl", o: Any = None):
        """
        Visit class declaration - generate class structure.
        """
        self.instanceField = []
        self.staticField = []
        self.current_class = node.name
        class_file = node.name + ".j"
        self.emit = Emitter(class_file)
        
        # Determine superclass
        superclass = node.superclass if node.superclass else "java/lang/Object"
        self.parent = superclass
        self.parentList[self.current_class] = superclass
        
        # Emit class prolog
        self.emit.print_out(self.emit.emit_prolog(node.name, superclass))
        
        # Process class members (attributes, methods, constructors, destructors)

        has_ctor = any(isinstance(m, ConstructorDecl) for m in node.members)

        for member in [m for m in node.members if isinstance(m, AttributeDecl)]:
            self.visit(member, o)

        if not has_ctor:
            self.visit_constructor_decl(
                ConstructorDecl(self.current_class, [], BlockStatement([], [])),
                o
            )
        if self.staticField:
            frame = Frame("<clinit>", PrimitiveType("void"))
            self.emit.print_out(self.emit.emit_method("<clinit>", FunctionType([], PrimitiveType("void")), True))

            for name, type, value in self.staticField:
                if isinstance(type, ArrayType) and value == None:
                    self.emit.print_out(self.emit.emit_push_iconst(type.size, frame))
                    if isinstance(type.element_type, ClassType):
                        self.emit.print_out(self.emit.jvm.emitANEWARRAY(type.element_type.class_name))
                    else:
                        self.emit.print_out(self.emit.emit_new_array(self.emit.get_full_type(type.element_type)))
                if value != None:
                    self.emit.print_out(self.visit(value, Access(frame, self.globalscope))[0])
                self.emit.print_out(self.emit.emit_put_static(
                    self.current_class + "/" + name, type, frame
                ))

            self.emit.print_out(self.emit.emit_return(PrimitiveType("void"), frame))
            self.emit.print_out(self.emit.emit_end_method(frame))
        for member in [m for m in node.members if not isinstance(m, AttributeDecl)]:
            self.visit(member, o)
        # Emit class epilog
        self.emit.emit_epilog()

    # ============================================================================
    # Attribute Declarations
    # ============================================================================

    def visit_attribute_decl(self, node: "AttributeDecl", o: Any = None):
        """
        Visit attribute declaration - generate field directives.
        TODO: Implement attribute initialization if needed
        """
        for attr in node.attributes:
            self.visit(attr, node)

    def visit_attribute(self, node: "Attribute", o: Any = None):
        """
        Visit individual attribute - generate field directive.
        """
        attr_decl = o  # AttributeDecl node
        class_name = self.current_class
        field_name = class_name + "/" + node.name
        # Emit field directive
        if attr_decl.is_static:
            self.emit.print_out(
                self.emit.emit_attribute(
                    node.name,
                    attr_decl.attr_type,
                    attr_decl.is_final
                )
            )
        else:
            # Instance field
            self.emit.print_out(
                self.emit.jvm.emitINSTANCEFIELD(
                    node.name,
                    self.emit.get_jvm_type(attr_decl.attr_type)
                )
            )
        
        # TODO: Handle initialization if node.init_value is not None
        if node.init_value != None or isinstance(attr_decl.attr_type, ArrayType):
            if attr_decl.is_static:
                self.staticField.append((node.name, attr_decl.attr_type, node.init_value))
            else:
                self.instanceField.append((node.name, attr_decl.attr_type, node.init_value))




    # ============================================================================
    # Method Declarations
    # ============================================================================

    def visit_method_decl(self, node: "MethodDecl", o: Any = None):
        """
        Visit method declaration - generate method code.
        """
        frame = Frame(node.name, node.return_type)
        self.generate_method(node, frame, node.is_static)

    def visit_constructor_decl(self, node: "ConstructorDecl", o: Any = None):
        frame = Frame("<init>", PrimitiveType("void"))

        is_static = False

        # Lấy superclass
        super_class = self.parent if self.parent else "java/lang/Object"

        # Lấy danh sách tham số
        param_types = [p.param_type for p in node.params]
        func_type = FunctionType(param_types, PrimitiveType("void"))

        # Emit method header
        self.emit.print_out(
            self.emit.emit_method("<init>", func_type, is_static)
        )

        frame.enter_scope(True)

        from_label = frame.get_start_label()
        to_label = frame.get_end_label()

        sym_list = []

        # === this ===
        this_idx = frame.get_new_index()
        self.emit.print_out(
            self.emit.emit_var(
                this_idx,
                "this",
                ClassType(self.current_class),
                from_label,
                to_label
            )
        )
        sym_list.append(Symbol("this", ClassType(self.current_class), Index(this_idx)))

        # === parameters ===
        for p in node.params:
            idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(
                    idx,
                    p.name,
                    p.param_type,
                    from_label,
                    to_label
                )
            )
            sym_list.append(Symbol(p.name, p.param_type, Index(idx)))

        # === bắt buộc gọi super() ===
        self.emit.print_out(self.emit.emit_label(from_label, frame))
        self.emit.print_out(self.emit.emit_read_var('this', ClassType(self.current_class), this_idx, frame))
        self.emit.print_out(
            self.emit.emit_invoke_special(
                frame,
                f"{super_class}/<init>",
                FunctionType([], PrimitiveType("void") )
            )
        )
        if self.instanceField:
            for name, type, value in self.instanceField:
                self.emit.print_out(self.emit.emit_read_var('this', ClassType(self.current_class), this_idx, frame))
                if isinstance(type, ArrayType) and value == None:
                    self.emit.print_out(self.emit.emit_push_iconst(type.size, frame))
                    if isinstance(type.element_type, ClassType):
                        self.emit.print_out(self.emit.jvm.emitANEWARRAY(type.element_type.class_name))
                    else:
                        self.emit.print_out(self.emit.emit_new_array(self.emit.get_full_type(type.element_type)))
                if value != None:
                    self.emit.print_out(self.visit(value, Access(frame, sym_list))[0])
                self.emit.print_out(self.emit.emit_put_field(self.current_class + "/" + name, type, frame))
        self.visit(node.body, SubBody(frame, sym_list))

        # === return ===
        self.emit.print_out(self.emit.emit_return(PrimitiveType("void"), frame))
        self.emit.print_out(self.emit.emit_label(to_label, frame))
        self.emit.print_out(self.emit.emit_end_method(frame))
        frame.exit_scope()


    def visit_destructor_decl(self, node: "DestructorDecl", o: Any = None):
        """
        Visit destructor declaration - generate destructor code.
        """
        # TODO: Implement destructor generation
        pass

    def visit_parameter(self, node: "Parameter", o: Any = None):
        """
        Visit parameter - register parameter in frame.
        """
        # This is handled in generate_method
        pass

    def generate_method(self, node: "MethodDecl", frame: Frame, is_static: bool):
        """
        Generate code for a method.
        
        Args:
            node: Method declaration node
            frame: Frame for this method
            is_static: Whether method is static
        """
        class_name = self.current_class
        method_name = node.name
        if method_name == 'main' and node.is_static and is_void_type(node.return_type):
            node.params.append(Parameter(ArrayType(PrimitiveType("string"),1), 'args'))
        # Build method signature
        param_types = [p.param_type for p in node.params]
        return_type = node.return_type
        # Create function type for method signature
        func_type = FunctionType(param_types, return_type)
        
        # Emit method directive
        self.emit.print_out(
            self.emit.emit_method(
                method_name,
                func_type,
                is_static
            )
        )

        frame.enter_scope(True)
        sym_list = []
        from_label = frame.get_start_label()
        to_label = frame.get_end_label()

        # Handle 'this' parameter for instance methods
        if not is_static:
            this_idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(
                    this_idx,
                    "this",
                    ClassType(class_name),
                    from_label,
                    to_label
                )
            )
            # Add 'this' to symbol list
            sym_list.append(Symbol("this", ClassType(class_name), Index(this_idx)))
        
        # Generate code for parameters
        param_start_idx = 0 if is_static else 1  # Skip 'this' for instance methods
        for i, param in enumerate(node.params):
            idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(
                    idx,
                    param.name,
                    param.param_type,
                    from_label,
                    to_label
                )
            )
            sym_list.append(Symbol(param.name, param.param_type, Index(idx)))
        # Add IO symbols

        sym_list = IO_SYMBOL_LIST + sym_list
        self.emit.print_out(self.emit.emit_label(from_label, frame))

        # Generate code for method body
        o = SubBody(frame, sym_list)
        self.visit(node.body, o)

        # Emit return if void
        if is_void_type(return_type):
            self.emit.print_out(self.emit.emit_return(return_type, frame))

        self.emit.print_out(self.emit.emit_label(to_label, frame))
        self.emit.print_out(self.emit.emit_end_method(frame))

        frame.exit_scope()


    # ============================================================================
    # Type System
    # ============================================================================

    def visit_primitive_type(self, node: "PrimitiveType", o: Any = None):
        pass

    def visit_array_type(self, node: "ArrayType", o: Any = None):
        pass

    def visit_class_type(self, node: "ClassType", o: Any = None):
        pass

    def visit_reference_type(self, node: "ReferenceType", o: Any = None):
        pass

    # ============================================================================
    # Statements
    # ============================================================================

    def visit_block_statement(self, node: "BlockStatement", o: SubBody = None):
        """
        Visit block statement - process variable declarations and statements.
        """
        if o is None:
            return
        
        # Process variable declarations
        for var_decl in node.var_decls:
            o = self.visit(var_decl, o)
        # Process statements
        for stmt in node.statements:
            self.visit(stmt, o)

    def visit_variable_decl(self, node: "VariableDecl", o: SubBody = None):
        """
        Visit variable declaration - register local variables.
        """
        if o is None:
            return o
        
        frame = o.frame
        from_label = frame.get_start_label()
        to_label = frame.get_end_label()
        new_sym = []
        for var in node.variables:
            idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(
                    idx,
                    var.name,
                    node.var_type,
                    from_label,
                    to_label
                )
            )
            # Add to symbol list
            new_sym.append(Symbol(var.name, node.var_type, Index(idx)))
            if isinstance(node.var_type, ArrayType):
                self.emit.print_out(self.emit.emit_push_iconst(node.var_type.size, o.frame))
                if isinstance(node.var_type.element_type, ClassType):
                    self.emit.print_out(self.emit.jvm.emitANEWARRAY(node.var_type.element_type.class_name))
                else:
                    self.emit.print_out(self.emit.emit_new_array(self.emit.get_full_type(node.var_type.element_type)))
                self.emit.print_out(self.emit.jvm.emitASTORE(idx))
            # Handle initialization if present
            if var.init_value is not None:
                # Generate code for initialization
                code, typ = self.visit(var.init_value, Access(frame, o.sym + new_sym))
                self.emit.print_out(code)
                self.emit.print_out(
                    self.emit.emit_write_var(var.name, node.var_type, idx, frame)
                )

        return SubBody(frame, new_sym + o.sym)

    def visit_variable(self, node: "Variable", o: Any = None):
        pass

    def visit_assignment_statement(self, node: "AssignmentStatement", o: SubBody = None):
        """
        Visit assignment statement - generate assignment code.
        """
        if o is None:
            return

        # Generate code for RHS
        code, typ = self.visit(node.rhs, Access(o.frame, o.sym))

        # Generate code for LHS
        lhs_code, lhs_type = self.visit(node.lhs, Access(o.frame, o.sym, is_left=True))

        if isinstance(node.lhs, IdLHS) or len([m for m in lhs_code if m == '\n']) == 1:
            self.emit.print_out(code)
            self.emit.print_out(lhs_code)
        else:
            idx = len(lhs_code) - lhs_code[::-1].find('\t')
            self.emit.print_out(lhs_code[:idx-1])
            self.emit.print_out(code)
            self.emit.print_out(lhs_code[idx-1:])


    def visit_if_statement(self, node: "IfStatement", o: Any = None):
            """
            Visit if statement.
            TODO: Implement if statement code generation
            """
            falseL = o.frame.get_new_label()
            outL = o.frame.get_new_label()
            c, t = self.visit(node.condition, Access(o.frame, o.sym))
            self.emit.print_out(c)
            self.emit.print_out(self.emit.emit_if_false(falseL, o.frame))

            self.visit(node.then_stmt ,o)

            if not isinstance(node.then_stmt, ReturnStatement):
                self.emit.print_out(self.emit.emit_goto(outL, o.frame))

            self.emit.print_out(self.emit.emit_label(falseL, o.frame))

            if node.else_stmt != None:
                self.visit(node.else_stmt, o)
            self.emit.print_out(self.emit.emit_label(outL, o.frame))


    def visit_for_statement(self, node: "ForStatement", o: Any = None):
        """
        Visit for statement.
        TODO: Implement for statement code generation
        """
        o.frame.enter_loop()
        cL = o.frame.get_continue_label()
        bL = o.frame.get_break_label()
        subL = o.frame.get_new_label()

        vC, vT = self.visit(node.start_expr, Access(o.frame, o.sym))
        self.emit.print_out(vC)
        sym = next(filter(lambda x: x.name == node.variable, o.sym), None)

        if sym is None:
            raise IllegalOperandException(f"Undeclared variable: {node.variable}")
        self.emit.print_out(self.emit.emit_write_var(sym.name, sym.type, sym.value.value, o.frame))

        self.emit.print_out(self.emit.emit_label(subL, o.frame))
        vC, vT = self.visit(Identifier(node.variable), Access(o.frame, o.sym))
        self.emit.print_out(vC)
        self.emit.print_out(self.emit.emit_dup(o.frame))
        endExpr, endExprT = self.visit(node.end_expr, Access(o.frame, o.sym))
        self.emit.print_out(endExpr)
        if node.direction == "to":
            self.emit.print_out(self.emit.jvm.emitIFICMPGT(bL))
            op = '+'
        else:
            self.emit.print_out(self.emit.jvm.emitIFICMPLT(bL))
            op = '-'
        self.visit(node.body, SubBody(o.frame, o.sym))

        self.emit.print_out(self.emit.emit_label(cL, o.frame))
        self.emit.print_out(self.emit.emit_push_iconst(1, o.frame))
        self.emit.print_out(self.emit.emit_add_op(op, PrimitiveType("int"), o.frame))
        self.emit.print_out(self.emit.emit_write_var(sym.name, sym.type, sym.value.value, o.frame))

        self.emit.print_out(self.emit.emit_goto(subL, o.frame))

        self.emit.print_out(self.emit.emit_label(bL, o.frame))
        self.emit.print_out(self.emit.emit_pop(o.frame))

        o.frame.exit_loop()



    def visit_break_statement(self, node: "BreakStatement", o: Any = None):
        """
        Visit break statement.
        TODO: Implement break statement code generation
        """
        self.emit.print_out(self.emit.emit_goto(o.frame.brk_label[-1], o.frame))

    def visit_continue_statement(self, node: "ContinueStatement", o: Any = None):
        """
        Visit continue statement.
        TODO: Implement continue statement code generation
        """
        self.emit.print_out(self.emit.emit_goto(o.frame.con_label[-1], o.frame))

    def visit_return_statement(self, node: "ReturnStatement", o: SubBody = None):
        """
        Visit return statement - generate return code.
        """
        if o is None:
            return
        
        # Generate code for return value
        code, typ = self.visit(node.value, Access(o.frame, o.sym))
        self.emit.print_out(code)
        # Emit return instruction
        self.emit.print_out(self.emit.emit_return(typ, o.frame))

    def visit_method_invocation_statement(
        self, node: "MethodInvocationStatement", o: Any = None
    ):
        """
        Visit method invocation statement.
        """
        # TODO: Implement method invocation statement
        self.emit.print_out(self.visit(node.method_call, Access(o.frame, o.sym))[0])

    # ============================================================================
    # Left-hand Side (LHS)
    # ============================================================================

    def visit_id_lhs(self, node: "IdLHS", o: Access = None):
        """
        Visit identifier LHS - generate code to write to variable.
        """
        if o is None:
            return "", None
        
        # Find symbol
        sym = next(filter(lambda x: x.name == node.name, o.sym), None)
        if sym is None:
            raise IllegalOperandException(f"Undeclared variable: {node.name}")
        
        if type(sym.value) is Index:
            code = self.emit.emit_write_var(
                sym.name, sym.type, sym.value.value, o.frame
            )
            return code, sym.type
        else:
            raise IllegalOperandException(f"Cannot assign to: {node.name}")

    def visit_postfix_lhs(self, node: "PostfixLHS", o: Any = None):
        """
        Visit postfix LHS (for member access, array access).
        TODO: Implement postfix LHS code generation
        """
        return self.visit(node.postfix_expr, o)

    # ============================================================================
    # Expressions
    # ============================================================================

    def visit_binary_op(self, node: "BinaryOp", o: Access = None):
        """
        Visit binary operation.
        TODO: Implement binary operation code generation
        """
        e1c, e1t = self.visit(node.left, o)
        e2c, e2t = self.visit(node.right, o)
        op = node.operator
        opc = ""
        if e1t.type_name == e2t.type_name:
            rt = e1t
        elif is_float_type(e1t):
            e2c += self.emit.emit_i2f(o.frame)
            rt = e1t
        elif is_float_type(e2t):
            e1c += self.emit.emit_i2f(o.frame)
            rt = e2t

        if op in ["+", "-"]:
            opc = self.emit.emit_add_op(op, rt, o.frame)
        elif op in ["\\", "*"]:
            opc = self.emit.emit_mul_op(op, rt, o.frame)
        elif op == "/":
            if is_int_type(e1t) and is_int_type(e2t):
                e1c += self.emit.emit_i2f(o.frame)
                e2c += self.emit.emit_i2f(o.frame)
                rt = PrimitiveType("float")
            opc = self.emit.emit_mul_op(op, rt, o.frame)
        elif op == "%":
            opc = self.emit.emit_mod(o.frame)
        elif op in ["&&", "||"]:
            outL = o.frame.get_new_label()
            opc += e1c
            opc += self.emit.emit_dup(o.frame)
            if op == "&&":
                opc += self.emit.emit_if_false(outL, o.frame)
                opc += e2c
                opc += self.emit.emit_and_op(o.frame)
            else:
                opc += self.emit.emit_if_true(outL, o.frame)
                opc += e2c
                opc += self.emit.emit_or_op(o.frame)
            rt = PrimitiveType("boolean")
        elif op == "^":
            opc = self.emit.jvm.emitNEW("java/lang/StringBuilder")+ self.emit.jvm.END
            opc += self.emit.emit_dup(o.frame)
            opc += self.emit.jvm.INDENT + "invokespecial java/lang/StringBuilder/<init>()V" + self.emit.jvm.END
            opc += e1c
            opc += self.emit.jvm.INDENT + "invokevirtual java/lang/StringBuilder/append(Ljava/lang/String;)Ljava/lang/StringBuilder;" + self.emit.jvm.END
            opc += e2c
            opc += self.emit.jvm.INDENT + "invokevirtual java/lang/StringBuilder/append(Ljava/lang/String;)Ljava/lang/StringBuilder;"+ self.emit.jvm.END
            opc += self.emit.jvm.INDENT + "invokevirtual java/lang/StringBuilder/toString()Ljava/lang/String;"+ self.emit.jvm.END
        else:
            opc = self.emit.emit_re_op(op, rt, o.frame)
            rt = PrimitiveType("boolean")
        if op not in ["^", "&&", "||"]:
            retStr = e1c + e2c + opc
        else:
            if op in ["&&", "||"]:
                opc += self.emit.emit_label(outL, o.frame)
            retStr = opc
        return retStr, rt


    def visit_unary_op(self, node: "UnaryOp", o: Access = None):
        """
        Visit unary operation.
        TODO: Implement unary operation code generation
        """
        if o is None:
            return "", None
        c, t = self.visit(node.operand, o)
        op = node.operator
        if op == "-":
            c += self.emit.emit_neg_op(t, o.frame)
        elif op == "!":
            c += self.emit.emit_not(t, o.frame)
        return c, t


    def visit_postfix_expression(self, node: "PostfixExpression", o: Access = None):
        """
        Visit postfix expression (method calls, member access, array access).
        TODO: Implement postfix expression code generation
        """
        is_static = False
        retCode = ""
        try:
            code, type = self.visit(node.primary, o)
            retCode += code
        except IllegalOperandException:
            code, type = "", CName(node.primary.name)
            is_static = True
        for op in node.postfix_ops:
            if isinstance(type, ClassType):
                type = CName(type.class_name)
            code, type, param = self.visit(op, Access(o.frame, o.sym + [Symbol("0", type, type)], False))
            if isinstance(op, MethodCall):
                if is_static:
                    code = self.emit.emit_invoke_static(code, type, o.frame)
                else:
                    code = self.emit.emit_invoke_virtual(code, type, o.frame)
                type = type.return_type
            elif isinstance(op, MemberAccess):
                if not o.is_left or op != node.postfix_ops[-1]:
                    if is_static:
                        code = self.emit.emit_get_static(code, type, o.frame)
                    else:
                        code = self.emit.emit_get_field(code, type, o.frame)
                else:
                    if is_static:
                        code = self.emit.emit_put_static(code, type, o.frame)
                    else:
                        code = self.emit.emit_put_field(code, type, o.frame)
            else:
                if not o.is_left or op != node.postfix_ops[-1]:
                    code += self.emit.emit_aload(type, o.frame)
                else:
                    code += self.emit.emit_astore(type, o.frame)
            is_static = False
            retCode += param + code
        return retCode, type
    def checkparent(self, className, name):
        if className == name:
            return True
        retName = className
        while retName != "java/lang/Object":
            if retName == name:
                return True
            retName = self.parentList[retName]
        return False
    def visit_method_call(self, node: "MethodCall", o: Access = None):
        """
        Visit method call.
        TODO: Implement method call code generation
        """
        retCode = ""
        method = next((m for m in o.sym + self.globalscope if (m.name == node.method_name) and (self.checkparent(o.sym[-1].value.value, m.value.value) or (m.name == 'this' and m.value.value == self.current_class))) , None)
        if method == None or type(method.type) != FunctionType:
            return "", None, ""
        for arg in node.args:
            retCode += self.visit(arg, Access(o.frame, o.sym))[0]
        return o.sym[-1].value.value + "/" + method.name, method.type, retCode

    def visit_member_access(self, node: "MemberAccess", o: Access = None):
        """
        Visit member access.
        TODO: Implement member access code generation
        """
        attr = next((m for m in o.sym + self.globalscope if (m.name == node.member_name) and (self.checkparent(o.sym[-1].value.value, m.value.value) or (m.name == 'this' and m.value.value == self.current_class))) , None)
        if attr == None:
            return "", None, ""
        return o.sym[-1].value.value + "/" + attr.name, attr.type, ""

    def visit_array_access(self, node: "ArrayAccess", o: Access = None):
        """
        Visit array access.
        TODO: Implement array access code generation
        """
        return self.visit(node.index, o)[0], o.sym[-1].type.element_type, ""

    def visit_object_creation(self, node: "ObjectCreation", o: Access = None):
        """
        Visit object creation.
        TODO: Implement object creation code generation
        """
        retCode = ""
        typeArgs = []
        o.frame.push()
        retCode += self.emit.jvm.emitNEW(node.class_name)
        retCode += self.emit.emit_dup(o.frame)
        for arg in node.args:
            code, t = self.visit(arg, o)
            retCode += code
            typeArgs.append(t)
        retCode += self.emit.emit_invoke_special(o.frame, node.class_name + "/" + "<init>", FunctionType(typeArgs, PrimitiveType("void")))
        return retCode, ClassType(node.class_name)

    def visit_identifier(self, node: "Identifier", o: Access = None):
        """
        Visit identifier - generate code to read variable.
        """
        if o is None:
            return "", None
        # Find symbol
        sym = next(filter(lambda x: x.name == node.name, o.sym), None)
        if sym is None:
            raise IllegalOperandException(f"Undeclared identifier: {node.name}")
        
        if type(sym.value) is Index:
            code = self.emit.emit_read_var(
                sym.name, sym.type, sym.value.value, o.frame
            )
            return code, sym.type
        else:
            raise IllegalOperandException(f"Cannot read: {node.name}")

    def visit_this_expression(self, node: "ThisExpression", o: Access = None):
        """
        Visit this expression - load 'this' reference.
        """
        if o is None:
            return "", None
        
        # Find 'this' in symbol table (should be at index 0 for instance methods)
        this_sym = next(filter(lambda x: x.name == "this", o.sym), None)
        if this_sym is None:
            raise IllegalOperandException("'this' not available in static context")
        
        if type(this_sym.value) is Index:
            code = self.emit.emit_read_var(
                "this", this_sym.type, this_sym.value.value, o.frame
            )
            return code, this_sym.type
        else:
            raise IllegalOperandException("Invalid 'this' reference")

    def visit_parenthesized_expression(
        self, node: "ParenthesizedExpression", o: Access = None
    ):
        """
        Visit parenthesized expression - just visit inner expression.
        """
        return self.visit(node.expr, o)

    # ============================================================================
    # Literals
    # ============================================================================

    def visit_int_literal(self, node: "IntLiteral", o: Access = None):
        """
        Visit integer literal - push integer constant.
        """
        if o is None:
            return "", None
        code = self.emit.emit_push_iconst(node.value, o.frame)
        return code, PrimitiveType("int")

    def visit_float_literal(self, node: "FloatLiteral", o: Access = None):
        """
        Visit float literal - push float constant.
        """
        if o is None:
            return "", None
        code = self.emit.emit_push_fconst(str(node.value), o.frame)
        return code, PrimitiveType("float")

    def visit_bool_literal(self, node: "BoolLiteral", o: Access = None):
        """
        Visit boolean literal - push boolean constant.
        """
        if o is None:
            return "", None
        value_str = "1" if node.value else "0"
        code = self.emit.emit_push_iconst(value_str, o.frame)
        return code, PrimitiveType("boolean")

    def visit_string_literal(self, node: "StringLiteral", o: Access = None):
        """
        Visit string literal - push string constant.
        """
        if o is None:
            return "", None
        code = self.emit.emit_push_const('"' + node.value + '"', PrimitiveType("string"), o.frame)
        return code, PrimitiveType("string")

    def visit_array_literal(self, node: "ArrayLiteral", o: Access = None):
        """
        Visit array literal.
        TODO: Implement array literal code generation
        """

        length = len(node.value)
        eletype = self.visit(node.value[0], Access(o.frame, o.sym))[1]
        retCode = ""
        retCode += self.emit.emit_push_iconst(length, o.frame)
        if isinstance(eletype, ClassType):
            retCode += self.emit.jvm.emitANEWARRAY(eletype.class_name)
        else:
            retCode += self.emit.emit_new_array(self.emit.get_full_type(eletype))
        idx = 0

        for x in node.value:
            retCode += self.emit.emit_dup(o.frame)
            retCode += self.emit.emit_push_iconst(idx, o.frame)
            retCode += self.visit(x, Access(o.frame, o.sym))[0]
            retCode += self.emit.emit_astore(eletype, o.frame)
            idx += 1
        return retCode, ArrayType(eletype, length)

    def visit_nil_literal(self, node: "NilLiteral", o: Access = None):
        """
        Visit nil literal - push null reference.
        """
        if o is None:
            return "", None
        o.frame.push()
        code = self.emit.jvm.emitPUSHNULL()
        return code, None  # Type will be determined by context

    def visit_static_member_access(self, node: "StaticMemberAccess", o: Any = None):
        pass

    def visit_method_invocation(self, node: "MethodInvocation", o: Any = None):
        pass

    def visit_static_method_invocation(
            self, node: "StaticMethodInvocation", o: Any = None
        ):
        for arg in node.args:
            self.visit(arg, o)