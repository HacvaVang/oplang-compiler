"""
Static Semantic Checker for OPLang Programming Language

This module implements a comprehensive static semantic checker using visitor pattern
for the OPLang object-oriented programming language. It performs type checking,
scope management, inheritance validation, and detects all semantic errors as
specified in the OPLang language specification.
"""

from functools import reduce
from typing import Dict, List, Set, Optional, Any, Tuple, Union, NamedTuple
from ..utils.visitor import ASTVisitor
from ..utils.nodes import (
    ASTNode, Program, ClassDecl, AttributeDecl, Attribute, MethodDecl,
    ConstructorDecl, DestructorDecl, Parameter, VariableDecl, Variable,
    AssignmentStatement, IfStatement, ForStatement, BreakStatement,
    ContinueStatement, ReturnStatement, MethodInvocationStatement,
    BlockStatement, PrimitiveType, ArrayType, ClassType, ReferenceType,
    IdLHS, PostfixLHS, BinaryOp, UnaryOp, PostfixExpression, PostfixOp,
    MethodCall, MemberAccess, ArrayAccess, ObjectCreation, Identifier,
    ThisExpression, ParenthesizedExpression, IntLiteral, FloatLiteral,
    BoolLiteral, StringLiteral, ArrayLiteral, NilLiteral
)
from .static_error import (
    StaticError, Redeclared, UndeclaredIdentifier, UndeclaredClass,
    UndeclaredAttribute, UndeclaredMethod, CannotAssignToConstant,
    TypeMismatchInStatement, TypeMismatchInExpression, TypeMismatchInConstant,
    MustInLoop, IllegalConstantExpression, IllegalArrayLiteral,
    IllegalMemberAccess, NoEntryPoint
)
class Type:
    value = None
class IntType(PrimitiveType):
    def __init__(self):
        super().__init__('int')
class FloatType(PrimitiveType):
    def __init__(self):
        super().__init__('float')
class BoolType(PrimitiveType):
    def __init__(self):
        super().__init__('boolean')
class StringType(PrimitiveType):
    def __init__(self):
        super().__init__('string')
class NilType(Type):
    pass
class ThisType(Type):
    pass
class VoidType(PrimitiveType):
    def __init__(self):
        super().__init__('void')
class Stmt:
    pass
class Member:
    def __init__(self, name, typ, is_final = False, args = None, is_static = False):
        self.name = name
        self.typ = typ
        self.is_final = is_final
        self.args = args
        self.is_static = is_static

class ClassInfo:
    construct = []
    def __init__(self, name, parent, mem, construct = []):
        self.name = name
        self.parent = parent
        self.mem = mem
        self.construct = construct

ProtoMethod = [
    Member('readInt', PrimitiveType('int'), True, [], True),
    Member('writeInt', PrimitiveType('void'), True, [PrimitiveType('int')], True),
    Member('writeIntLn', PrimitiveType('void'), True, [PrimitiveType('int')], True),
    Member('readFloat', PrimitiveType('float'), True, [], True),
    Member('writeFloat', PrimitiveType('void'), True, [PrimitiveType('float')], True),
    Member('writeFloatLn', PrimitiveType('void'), True, [PrimitiveType('float')], True),
    Member('readBool', PrimitiveType('boolean'), True, [], True),
    Member('writeBool', PrimitiveType('void'), True, [PrimitiveType('boolean')], True),
    Member('writeBoolLn', PrimitiveType('void'), True, [PrimitiveType('boolean')], True),
    Member('readStr', PrimitiveType('string'), True, [], True),
    Member('writeStr', PrimitiveType('void'), True, [PrimitiveType('string')], True),
    Member('writeStrLn', PrimitiveType('void'), True, [PrimitiveType('string')], True),
]

ProtoClass = ClassInfo('io', None, ProtoMethod)

class StaticChecker(ASTVisitor):
    """
    Stateless static semantic checker for OPLang using visitor pattern.

    Checks for all 10 error types specified in OPLang semantic constraints:
    1. Redeclared - Variables, constants, attributes, classes, methods, parameters
    2. Undeclared - Identifiers, classes, attributes, methods
    3. CannotAssignToConstant - Assignment to final variables/attributes
    4. TypeMismatchInStatement - Type incompatibilities in statements
    5. TypeMismatchInExpression - Type incompatibilities in expressions
    6. TypeMismatchInConstant - Type incompatibilities in constant declarations
    7. MustInLoop - Break/continue outside loop contexts
    8. IllegalConstantExpression - Invalid expressions in constant initialization
    9. IllegalArrayLiteral - Inconsistent types in array literals
    10. IllegalMemberAccess - Improper access to static/instance members

    Also checks for valid entry point: static void main() with no parameters.
    """
    def visit_program(self, node: "Program", o: Any = None):
        envs =  GetEnv().visit(node, [])
        for index in range(len(node.class_decls)):
            self.visit(node.class_decls[index], [envs, [envs[index+1]], []])
        check = next((True for classinfo in envs for entry in classinfo.typ.mem if (entry.name == 'main' and entry.is_static == True and self.checkTyp(entry.typ, PrimitiveType('void'), o) and entry.args == []) ), False)
        if not check:
            raise NoEntryPoint()

    def visit_class_decl(self, node: "ClassDecl", o: Any = None):
        list(map(lambda x: self.visit(x, o), [x for x in node.members]))

    def checkParent(self, lhs:"ClassInfo", rhs:"ClassInfo", o):
        if lhs.name == rhs.name:
            return True
        if rhs.parent == None:
            return False
        return self.checkParent(lhs, self.visit(Identifier(rhs.parent), o).typ, o)

    def checkTyp(self, lhs, rhs, o, assign = False):
        if isinstance(lhs, Member):
            return self.checkTyp(lhs.typ, rhs, o, assign)

        if isinstance(rhs, Member):
            return self.checkTyp(lhs, rhs.typ, o, assign)

        if isinstance(lhs, ClassType):
            return self.checkTyp(self.visit(lhs, o), rhs, o, assign)

        if isinstance(rhs, ClassType):
            return self.checkTyp(lhs, self.visit(rhs, o), o, assign)

        if isinstance(lhs, PrimitiveType) and isinstance(rhs, PrimitiveType):
            if assign == True and lhs.type_name == 'float' and rhs.type_name == 'int':
                return True
            return lhs.type_name == rhs.type_name

        if isinstance(lhs, ArrayType) and isinstance(rhs, ArrayType):
            return self.checkTyp(lhs.element_type, rhs.element_type, o, assign) and lhs.size == rhs.size

        if isinstance(lhs, ClassInfo) and isinstance(rhs, ClassInfo):
            return self.checkParent(lhs, rhs, o)
        return False

    #__init__(self, name, typ, is_final = False, args = None, is_static = False):
    def visit_attribute_decl(self, node: "AttributeDecl", o: Any = None):
        if isinstance(node.attr_type, ClassType):
            if not any(m.typ.name == node.attr_type.class_name for m in o[0]):
                raise UndeclaredClass(node.attr_type.class_name)
        attError = list(map(lambda x : self.visit(x, o), node.attributes))
        if False not in attError:
            return o
        if node.is_final:
            raise TypeMismatchInConstant(node)
        raise TypeMismatchInStatement(node)

    def visit_attribute(self, node: "Attribute", o: Any = None):
        preAttTyp = next((att for att in o[1][0].typ.mem if att.name == node.name and att.args == None), None)
        attTyp = preAttTyp.typ
        if not node.init_value:
            return preAttTyp
        valTyp = self.visit(node.init_value, o) if node.init_value != None else None
        if valTyp != None:
            if self.checkTyp(valTyp, PrimitiveType('void'), o):
                if preAttTyp.is_final == True:
                    raise IllegalConstantExpression(node.init_value)
                raise TypeMismatchInExpression(node.init_value)
            if (preAttTyp.is_final == True and valTyp.is_final == False):
                raise IllegalConstantExpression(node.init_value)
        return preAttTyp if self.checkTyp(attTyp, valTyp, o) else False

    def visit_method_decl(self, node: "MethodDecl", o: Any = None):
        if any(m.name == node.name for m in o[-1]):
            raise Redeclared('Method', node.name)
        para = []
        if node.params != None:
            para = reduce(lambda acc, cur: self.visit(cur, acc), node.params, [])
        self.visit(node.body, o + [("Para",para,node)])
        return o

    def visit_constructor_decl(self, node: "ConstructorDecl", o: Any = None):
        listPara = reduce(lambda acc, cur: self.visit(cur, acc), node.params, [])
        self.visit(node.body, o + [[Member('0constructordecl', Stmt())], ("Para",listPara,node)])
        return o

    def visit_destructor_decl(self, node: "DestructorDecl", o: Any = None):
        self.visit(node.body, o)
        return o

    def visit_parameter(self, node: "Parameter", o: Any = None):
        if any(node.name == m.name for m in o):
            raise Redeclared('Parameter', node.name)
        return o + [Member(node.name, node.param_type)]

    def visit_primitive_type(self, node: "PrimitiveType", o: Any = None):
        if node.type_name == 'int':
            return PrimitiveType('int')
        if node.type_name == 'float':
            return PrimitiveType('float')
        if node.type_name == 'boolean':
            return PrimitiveType('boolean')
        if node.type_name == 'string':
            return PrimitiveType('string')
        return PrimitiveType('void')

    def visit_array_type(self, node: "ArrayType", o: Any = None):
        return Member('arraytype', node)

    def visit_class_type(self, node: "ClassType", o: Any = None):
        if node.class_name == 'io':
            return ProtoClass
        return (next((m.typ for m in o[0] if m.name == node.class_name), False))

    def visit_reference_type(self, node: "ReferenceType", o: Any = None):
        return node.referenced_type

    def visit_block_statement(self, node: "BlockStatement", o: Any = None):
        new_env = o + [[]]
        if len(o[-1]) > 1 and o[-1][0] == "Para":
            methodcheck = [o[-1][2]] if isinstance(o[-1][2], MethodDecl) or isinstance(o[-1][2], ConstructorDecl)  else []
            new_env = o[:-1] + [methodcheck] + [o[-1][1] + []]
        if node.var_decls:
            new_env = reduce(lambda acc,cur: self.visit(cur,acc), node.var_decls, new_env)
        if node.statements:
            reduce(lambda acc, cur: self.visit(cur, acc), node.statements, new_env)
        return new_env

    def visit_variable_decl(self, node: "VariableDecl", o: Any = None):
        if isinstance(node.var_type, ClassType):
            if not any(m.name == node.var_type.class_name for m in o[0]):
                raise UndeclaredClass(node.var_type.class_name)
        try:
            new_env = reduce(lambda acc, cur: self.visit(cur,acc), node.variables, o)
        except Redeclared as e:
            if node.is_final:
                raise Redeclared('Constant', e.name)
            raise e
        check_list = [x for x in new_env[-1] if x not in o[-1]]
        diffTyp = next((m.typ for m in check_list if not self.checkTyp(self.visit(node.var_type, o), m.typ, o)), None)
        if diffTyp != None:
            if self.checkTyp(node.var_type, PrimitiveType('float'), o) and self.checkTyp(diffTyp, PrimitiveType('int'), o):
                None
            else:
                if node.is_final:
                    raise TypeMismatchInConstant(node)
                raise TypeMismatchInStatement(node)
        newO = [Member(x.name, x.typ , x.is_final) for x in check_list]
        if node.is_final:
            errorFin = next(
                (m for mem in newO for m in node.variables
                    if m.name == mem.name and mem.typ != None and not mem.is_final ),
                False
            )
            if errorFin != False:
                raise IllegalConstantExpression(errorFin.init_value)
        return o[:-1] + [o[-1] + [Member(x.name, x.typ if x.typ != None else node.var_type, node.is_final) for x in check_list]]

    def visit_variable(self, node: "Variable", o: Any = None):
        if any(m.name == node.name for m in o[-1]):
            raise Redeclared('Variable', node.name)
        valTyp = self.visit(node.init_value, o) if node.init_value != None else None
        if valTyp != None:
            if self.checkTyp(valTyp, PrimitiveType('void'), o):
                raise TypeMismatchInExpression(node.init_value)
            return o[:-1] + [o[-1] + [Member(node.name, valTyp.typ, valTyp.is_final)]]
        return o[:-1] + [o[-1] + [Member(node.name, valTyp)]]

    def visit_assignment_statement(self, node: "AssignmentStatement", o: Any = None):
        lhsTyp = self.visit(node.lhs, o)
        if lhsTyp is False:
            raise CannotAssignToConstant(node)
        rhsTyp = self.visit(node.rhs, o)
        if self.checkTyp(rhsTyp, PrimitiveType('void'), o):
            raise TypeMismatchInExpression(node.rhs)
        if self.checkTyp(lhsTyp, rhsTyp, o):
            return o
        elif self.checkTyp(lhsTyp, PrimitiveType('float'), o) and self.checkTyp(rhsTyp, PrimitiveType('int'), o):
            return o
        raise TypeMismatchInStatement(node)

    def visit_if_statement(self, node: "IfStatement", o: Any = None):
        if not self.checkTyp(self.visit(node.condition, o), PrimitiveType('boolean'), o):
            raise TypeMismatchInStatement(node)
        self.visit(node.then_stmt, o)
        if node.else_stmt == None:
            return o
        if node.else_stmt:
            if isinstance(node.else_stmt, list):
                list(map(lambda x: self.visit(x, o), node.else_stmt))
            else:
                self.visit(node.else_stmt, o)
        return o

    def visit_for_statement(self, node: "ForStatement", o: Any = None):
        var = self.visit(Identifier(node.variable), o)
        if var == None:
            raise UndeclaredIdentifier(node.variable)
        StartExpr = self.visit(node.start_expr, o).typ
        EndExpr = self.visit(node.end_expr, o).typ
        if not self.checkTyp(PrimitiveType('int'), var.typ, o):
            raise TypeMismatchInStatement(node)
        if var.is_final is True:
            raise CannotAssignToConstant(node)
        if not self.checkTyp(PrimitiveType('int'), StartExpr, o) or not self.checkTyp(PrimitiveType('int'), EndExpr, o):
            raise TypeMismatchInStatement(node)
        if node.direction not in ["to", "downto"]:
            raise TypeMismatchInStatement(node)
        self.visit(node.body, o[:-1] + [o[-1] + [Member('forstmt', Stmt())]])
        return o

    def visit_break_statement(self, node: "BreakStatement", o: Any = None):
        if any(len(m) > 0 and m[-1].name == 'forstmt' and isinstance(m[-1].typ, Stmt) for m in o):
            return o
        raise MustInLoop(node)

    def visit_continue_statement(self, node: "ContinueStatement", o: Any = None):
        if any(len(m) > 0 and m[-1].name == 'forstmt' and isinstance(m[-1].typ, Stmt) for m in o):
            return o
        raise MustInLoop(node)

    def visit_return_statement(self, node: "ReturnStatement", o: Any = None):
        try:
            checkmethod = next((m[-1] for m in reversed(o) if len(m) > 0 and isinstance(m[-1], MethodDecl)), None)
        except TypeMismatchInExpression:
            raise TypeMismatchInStatement(node)
        if checkmethod != None:
            if not self.checkTyp(checkmethod.return_type, self.visit(node.value, o) , o, True):
                raise TypeMismatchInStatement(node)
        return o

    def visit_method_invocation_statement(
        self, node: "MethodInvocationStatement", o: Any = None
    ):
        try:
            self.visit(node.method_call, o)
        except TypeMismatchInExpression as e:
            if e.expr in [m for m in node.method_call.postfix_ops]:
                raise TypeMismatchInStatement(node)
            raise e
        return o

    def visit_id_lhs(self, node: "IdLHS", o: Any = None):
        check = self.visit(Identifier(node.name), o)
        if check.is_final and not any(len(m)>0 and m[-1].name == '0constructordecl' and isinstance(m[-1].typ, Stmt) for m in o):
            return False
        return check

    def visit_postfix_lhs(self, node: "PostfixLHS", o: Any = None):
        check = self.visit(node.postfix_expr, o)
        if check.is_final and not any(len(m)>0 and m[-1].name == '0constructordecl' and isinstance(m[-1].typ, Stmt) for m in o):
            return False
        return check

    def visit_binary_op(self, node: "BinaryOp", o: Any = None):
        leftTyp = self.visit(node.left, o)
        leftfin = leftTyp.is_final

        rightTyp = self.visit(node.right, o)
        rightfin = rightTyp.is_final

        op = node.operator

        if op in ['&&', '||']:
            if self.checkTyp(leftTyp, rightTyp, o) and self.checkTyp(leftTyp, PrimitiveType('boolean'), o):
                return Member('expr', PrimitiveType('boolean'), leftfin or rightfin)
        elif op in ['==', '!=']:
            if self.checkTyp(leftTyp, rightTyp, o) and (self.checkTyp(leftTyp, PrimitiveType('int'), o) or self.checkTyp(leftTyp, PrimitiveType('boolean'), o)):
                return Member('expr', PrimitiveType('boolean'), leftfin or rightfin)
        elif op in ['>', '<', '>=', '<=']:
            if self.checkTyp(leftTyp, rightTyp, o) and (self.checkTyp(leftTyp, PrimitiveType('int'), o) or self.checkTyp(leftTyp, PrimitiveType('float'), o)):
                return Member('expr', PrimitiveType('boolean'), leftfin or rightfin)
        elif op == '^':
            if self.checkTyp(leftTyp, PrimitiveType('string'), o) and self.checkTyp(rightTyp, PrimitiveType('string'), o):
                return Member('expr', PrimitiveType('string'), leftfin or rightfin)
        elif op in ['\\','%']:
            if self.checkTyp(leftTyp, PrimitiveType('int'), o) and self.checkTyp(rightTyp, PrimitiveType('int'), o):
                return Member('expr', PrimitiveType('int'), leftfin or rightfin)
        elif op == '/':
            if any(self.checkTyp(leftTyp, m, o) and self.checkTyp(rightTyp, m, o) for m in [PrimitiveType('float'), PrimitiveType('int')]):
                return Member('expr', PrimitiveType('float'), leftfin or rightfin)
        elif op in ['+','-','*']:
            if any(self.checkTyp(leftTyp, m, o) for m in [PrimitiveType('float'), PrimitiveType('int')]) and any(self.checkTyp(rightTyp, m, o) for m in [PrimitiveType('float'), PrimitiveType('int')]):
                if self.checkTyp(leftTyp, rightTyp, o):
                    return Member('expr', leftTyp, leftfin or rightfin)
                return Member('expr', PrimitiveType('float'), leftfin or rightfin)
        raise TypeMismatchInExpression(node)

    def visit_unary_op(self, node: "UnaryOp", o: Any = None):
        reTyp = self.visit(node.operand, o)
        if node.operator == '!' and self.checkTyp(reTyp, PrimitiveType('boolean'), o):
            return Member('expr', PrimitiveType('boolean'))
        elif node.operator != '!' and any(self.checkTyp(reTyp, m, o) for m in [PrimitiveType('float'), PrimitiveType('int')]):
            return Member('expr', reTyp.typ)
        raise TypeMismatchInExpression(node)

    #    def __init__(self, name, typ, is_final = False, args = None, is_static = False):
    def visit_postfix_expression(self, node: "PostfixExpression", o: Any = None):
        reTyp = self.visit(node.primary, o)
        checkStatic = True
        for op in node.postfix_ops:
            if not any(isinstance(reTyp.typ, m) for m in [ClassType, ClassInfo, ArrayType]):
                raise TypeMismatchInExpression(op)
            pre = reTyp
            reTyp = self.visit(op, o + [[reTyp]])
            if reTyp == None:
                raise TypeMismatchInExpression(op)
            if checkStatic and not isinstance(op, ArrayAccess):
                if reTyp.is_static and pre.name != pre.typ.name:
                    raise IllegalMemberAccess(op)
                elif not reTyp.is_static and pre.name == pre.typ.name:
                    raise IllegalMemberAccess(op)
                checkStatic = False
                continue
            if reTyp.is_static:
                raise IllegalMemberAccess(node)
        return reTyp

    def visit_method_call(self, node: "MethodCall", o: Any = None):
        curClass = o[-1][0].typ
        if isinstance(curClass, ClassType):
            curClass = self.visit(Identifier(curClass.class_name), o ).typ
        if not isinstance(curClass, ClassInfo):
            return None
        reMethod = next((mem for mem in curClass.mem if mem.name == node.method_name and mem.args != None),None)
        if reMethod == None:
            raise UndeclaredMethod(node.method_name)
        argsMethod = [arg for arg in reMethod.args]
        argsCheck = [self.visit(arg, o) if not isinstance(self.visit(arg, o), Member) else self.visit(arg, o).typ for arg in node.args]
        if len(argsMethod) != len(argsCheck):
            return None
        for index in range(len(argsMethod)):
            if isinstance(argsMethod[index], PrimitiveType) and isinstance(argsMethod[index], PrimitiveType):
                if argsMethod[index].type_name == 'float' and argsCheck[index].type_name == 'int':
                    continue
            if not self.checkTyp(argsMethod[index], argsCheck[index], o):
                return None
        if reMethod.typ == PrimitiveType('void'):
            raise TypeMismatchInExpression(node)
        return reMethod

    def visit_member_access(self, node: "MemberAccess", o: Any = None):
        curClass = o[-1][0].typ
        if isinstance(curClass, ClassType):
            curClass = self.visit(Identifier(curClass.class_name), o ).typ
        if not isinstance(curClass, ClassInfo):
            return None
        reAtt = next((mem for mem in curClass.mem if mem.name == node.member_name and mem.args == None),None)
        if reAtt == None:
            raise UndeclaredAttribute(node.member_name)
        return reAtt

    def visit_array_access(self, node: "ArrayAccess", o: Any = None):
        if not isinstance(o[-1][-1].typ, ArrayType):
            raise TypeMismatchInExpression(node)
        indexTyp = self.visit(node.index, o[:-1])
        if isinstance(indexTyp, Member):
            indexTyp = indexTyp.typ
        if not self.checkTyp(indexTyp, PrimitiveType('int'), o):
            raise TypeMismatchInExpression(node)
        return Member('arrayaccess', o[-1][-1].typ.element_type, False)

    def visit_object_creation(self, node: "ObjectCreation", o: Any = None):
        classN = next((m for m in o[0] if m.name == node.class_name) ,None)
        obArgs = [self.visit(m, o) for m in node.args]
        if classN == None:
            raise UndeclaredClass(node.class_name)
        classN = classN.typ
        if obArgs == []:
            return Member('new', classN, True)
        constructList = [m.args for m in classN.mem if m.name == '0constructor']
        if any(
            len(args) == len(obArgs) and ([index for index in range(len(args)) if not self.checkTyp(args[index], obArgs[index], o)] == [])
            for args in constructList
        ):
            return Member('new', classN, True)
        raise TypeMismatchInExpression(node)
    def visit_static_method_invocation(
        self, node: "StaticMethodInvocation", o: Any = None
    ):
        pass

    def visit_static_member_access(self, node: "StaticMemberAccess", o: Any = None):
        pass

    def visit_method_invocation(self, node: "MethodInvocation", o: Any = None):
        self.visit(node.method_call, o)
        return o

    def visit_int_literal(self, node: "IntLiteral", o: Any = None):
        return Member('int', PrimitiveType('int'), True)

    def visit_float_literal(self, node: "FloatLiteral", o: Any = None):
        return Member('float', PrimitiveType('float'), True)

    def visit_bool_literal(self, node: "BoolLiteral", o: Any = None):
        return Member('boolean', PrimitiveType('boolean'), True)

    def visit_string_literal(self, node: "StringLiteral", o: Any = None):
        return Member('string', PrimitiveType('string'), True)

    def visit_identifier(self, node: "Identifier", o: Any = None):
        if node.name == 'this':
            return self.visit(ThisExpression(), o)
        Iden = next((x for env in reversed(o) for x in reversed(env) if x.name == node.name and not isinstance(x.typ, MethodDecl)), None)
        if Iden == None:
            raise UndeclaredIdentifier(node.name)
        return Iden

    def visit_this_expression(self, node: "ThisExpression", o: Any = None):
        expr = next((m for env in o for m in env if isinstance(m, MethodDecl)), None)
        if expr != None and expr.is_static:
            raise IllegalMemberAccess(node)
        return Member('this', o[1][0].typ)

    def visit_parenthesized_expression(
        self, node: "ParenthesizedExpression", o: Any = None
    ):
        return self.visit(node.expr, o)

    def visit_array_literal(self, node: "ArrayLiteral", o: Any = None):
        if all(type(ele) is type(node.value[0]) for ele in node.value):
            return Member('array', ArrayType(self.visit(node.value[0], []).typ, len(node.value)), True)
        raise IllegalArrayLiteral(node)

    def visit_nil_literal(self, node: "NilLiteral", o: Any = None):
        return Member('nil',PrimitiveType('void'), True)

def getMemSuper(super, mem, o):
    superClass = next((m for m in o if m.name == super and isinstance(m.typ, ClassInfo)), None)
    if superClass == None:
        return mem
    return list({m.name: m for m in superClass.typ.mem + mem}.values())

class GetEnv(ASTVisitor):
    def visit_program(self, ctx: "Program", o: Any = None):
        return reduce(lambda acc,cur: self.visit(cur, acc), ctx.class_decls, [Member('io', ProtoClass)])
    def visit_class_decl(self, ctx: "ClassDecl", o: Any = None):
        if any(m.name == ctx.name for m in o):
            raise Redeclared('Class', ctx.name)
        mem = reduce(lambda acc, cur: self.visit(cur, acc), ctx.members, [])
        if ctx.superclass != None:
            if not any(m.name == ctx.superclass for m in o):
                raise UndeclaredClass(ctx.superclass)
            mem = getMemSuper(ctx.superclass, mem, o)
        return o + [Member(ctx.name, ClassInfo(ctx.name, ctx.superclass, mem))]
    #__init__(self, name, typ, is_final = False, args = None, is_static = False):
    def visit_attribute_decl(self, ctx: "AttributeDecl", o: Any = None):
        try:
            vars = reduce(lambda acc, cur: self.visit(cur, acc), ctx.attributes, o)
        except Redeclared as e:
            if ctx.is_final:
                raise Redeclared('Constant', e.name)
            raise e
        return o + [Member(x.name, ctx.attr_type, ctx.is_final, None, ctx.is_static) for x in vars]

    def visit_attribute(self, ctx: "Attribute", o: Any = None):
        if any(m.name == ctx.name for m in o):
            raise Redeclared('Attribute', ctx.name)
        return o + [Member(ctx.name, None)]

    def visit_variable_decl(self, ctx: "VariableDecl", o: Any = None):
        pass

    def visit_variable(self, ctx: "Variable", o: Any = None):
        pass
       #__init__(self, name, typ, is_final = False, args = None, is_static = False):
    def visit_method_decl(self, ctx: "MethodDecl", o: Any = None):
        if any(m.name == ctx.name for m in o):
            raise Redeclared('Method', ctx.name)
        return o + [Member(ctx.name, ctx.return_type, False, list(map(lambda x: self.visit(x, o), ctx.params) if ctx.params != None else []), ctx.is_static)]

    def visit_parameter(self, ctx: "Parameter", o: Any = None):
        if ctx.name in o:
            raise Redeclared('Parameter', ctx.name)
        return ctx.param_type

    def visit_constructor_decl(self, node: "ConstructorDecl", o: Any = None):
        for x in o:
            if node.name == x.name:
                x.construct = x.construct + [[list(map(lambda m : self.visit(m, []), node.params))]]
        new_env = o + [Member('0constructor', PrimitiveType('void'), False, list(map(lambda m : self.visit(m, []), node.params)))]
        return new_env

    def visit_destructor_decl(self, node: "DestructorDecl", o: Any = None):
        if '0destructor' in [m.name for m in o]:
            raise Redeclared('Destructor', node.name)
        new_env = o + [Member('0destructor',PrimitiveType('void'), False)]
        return new_env

    def visit_primitive_type(self, node: "PrimitiveType", o: Any = None):
        pass

    def visit_array_type(self, node: "ArrayType", o: Any = None):
        pass

    def visit_class_type(self, node: "ClassType", o: Any = None):
        pass

    def visit_reference_type(self, node: "ReferenceType", o: Any = None):
        pass

    def visit_block_statement(self, node: "BlockStatement", o: Any = None):
        pass

    def visit_variable(self, node: "Variable", o: Any = None):
        pass

    def visit_assignment_statement(self, node: "AssignmentStatement", o: Any = None):
        pass

    def visit_if_statement(self, node: "IfStatement", o: Any = None):
        pass

    def visit_for_statement(self, node: "ForStatement", o: Any = None):
        pass

    def visit_break_statement(self, node: "BreakStatement", o: Any = None):
        pass

    def visit_continue_statement(self, node: "ContinueStatement", o: Any = None):
        pass

    def visit_return_statement(self, node: "ReturnStatement", o: Any = None):
        pass

    def visit_method_invocation_statement(
        self, node: "MethodInvocationStatement", o: Any = None
    ):
        pass

    def visit_id_lhs(self, node: "IdLHS", o: Any = None):
        pass

    def visit_postfix_lhs(self, node: "PostfixLHS", o: Any = None):
        pass

    def visit_binary_op(self, node: "BinaryOp", o: Any = None):
        pass

    def visit_unary_op(self, node: "UnaryOp", o: Any = None):
        pass

    def visit_postfix_expression(self, node: "PostfixExpression", o: Any = None):
        pass

    def visit_method_call(self, node: "MethodCall", o: Any = None):
        pass

    def visit_member_access(self, node: "MemberAccess", o: Any = None):
        pass

    def visit_array_access(self, node: "ArrayAccess", o: Any = None):
        pass

    def visit_object_creation(self, node: "ObjectCreation", o: Any = None):
        pass

    def visit_static_method_invocation(
        self, node: "StaticMethodInvocation", o: Any = None
    ):
        pass

    def visit_static_member_access(self, node: "StaticMemberAccess", o: Any = None):
        pass

    def visit_method_invocation(self, node: "MethodInvocation", o: Any = None):
        pass

    def visit_identifier(self, node: "Identifier", o: Any = None):
        pass

    def visit_this_expression(self, node: "ThisExpression", o: Any = None):
        pass

    def visit_parenthesized_expression(
        self, node: "ParenthesizedExpression", o: Any = None
    ):
        pass

    def visit_int_literal(self, node: "IntLiteral", o: Any = None):
        pass

    def visit_float_literal(self, node: "FloatLiteral", o: Any = None):
        pass

    def visit_bool_literal(self, node: "BoolLiteral", o: Any = None):
        pass

    def visit_string_literal(self, node: "StringLiteral", o: Any = None):
        pass

    def visit_array_literal(self, node: "ArrayLiteral", o: Any = None):
        pass

    def visit_nil_literal(self, node: "NilLiteral", o: Any = None):
        pass

