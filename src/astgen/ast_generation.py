"""
AST Generation module for OPLang programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""

from functools import reduce
from build.OPLangVisitor import OPLangVisitor
from build.OPLangParser import OPLangParser
from src.utils.nodes import *

class ASTGeneration(OPLangVisitor):

    # Visit a parse tree produced by OPLangParser#program.
    def visitProgram(self, ctx:OPLangParser.ProgramContext):
        #print(str(Program(self.visit(ctx.listclassdecl()))))
        return Program(self.visit(ctx.listclassdecl()))


    # Visit a parse tree produced by OPLangParser#listclassdecl.
    def visitListclassdecl(self, ctx:OPLangParser.ListclassdeclContext):
        if ctx.listclassdecl():
            return [self.visit(ctx.classdecl())] + self.visit(ctx.listclassdecl())
        return [self.visit(ctx.classdecl())]


    # Visit a parse tree produced by OPLangParser#litnumber.
    def visitLitnumber(self, ctx:OPLangParser.LitnumberContext):
        if ctx.LITINT():
            return IntLiteral(int(ctx.LITINT().getText()))
        return FloatLiteral(float(ctx.LITFLOAT().getText() ))

    # Visit a parse tree produced by OPLangParser#litboolean.
    def visitLitboolean(self, ctx:OPLangParser.LitbooleanContext):
        if ctx.TRUE():
            return BoolLiteral(True);
        return BoolLiteral(False);


    # Visit a parse tree produced by OPLangParser#arraylit.
    def visitArraylit(self, ctx:OPLangParser.ArraylitContext):
        return ArrayLiteral(self.visit(ctx.suparraylit()))

    # Visit a parse tree produced by OPLangParser#suparraylit.
    def visitSuparraylit(self, ctx:OPLangParser.SuparraylitContext):
        if ctx.COMMA():
            return [self.visit(ctx.arraylittype())] + self.visit(ctx.suparraylit() )
        return [self.visit(ctx.arraylittype())]

    # Visit a parse tree produced by OPLangParser#arraylittype.
    def visitArraylittype(self, ctx:OPLangParser.ArraylittypeContext):
        return self.visit(ctx.expr())


    # Visit a parse tree produced by OPLangParser#returnlist.
    def visitReturnlist(self, ctx:OPLangParser.ReturnlistContext):
        return self.visitChildren(ctx).getText()


    # Visit a parse tree produced by OPLangParser#eletype.
    def visitEletype(self, ctx:OPLangParser.EletypeContext):
        if ctx.IDENTIFIER():
            return ClassType(ctx.IDENTIFIER().getText())
        return PrimitiveType(ctx.getChild(0).getText())


    # Visit a parse tree produced by OPLangParser#type.
    def visitType(self, ctx:OPLangParser.TypeContext):
        #print(ctx.getChild(0).getText())
        if ctx.arraytype():
            return self.visit(ctx.arraytype())
        if ctx.IDENTIFIER():
            return ClassType(ctx.IDENTIFIER().getText())
        return PrimitiveType(ctx.getChild(0).getText())

    # Visit a parse tree produced by OPLangParser#returntype.
    def visitReturntype(self, ctx:OPLangParser.ReturntypeContext):
        if ctx.arraytype():
            return self.visit(ctx.arraytype())
        if ctx.reftype():
            return self.visit(ctx.reftype())
        if ctx.IDENTIFIER():
            return ClassType(ctx.IDENTIFIER().getText())
        return PrimitiveType(ctx.getChild(0).getText())

    # Visit a parse tree produced by OPLangParser#suptype.
    def visitSuptype(self, ctx:OPLangParser.SuptypeContext):
        if ctx.arraytype():
            return self.visit(ctx.arraytype())
        if ctx.IDENTIFIER():
            return ClassType(ctx.IDENTIFIER().getText())
        return PrimitiveType(ctx.getChild(0).getText())


    # Visit a parse tree produced by OPLangParser#returnele.
    def visitReturnele(self, ctx:OPLangParser.ReturneleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#reftype.
    def visitReftype(self, ctx:OPLangParser.ReftypeContext):
        return ReferenceType(self.visit(ctx.suptype()))


    # Visit a parse tree produced by OPLangParser#arraytype.
    def visitArraytype(self, ctx:OPLangParser.ArraytypeContext):
        return ArrayType(self.visit(ctx.eletype()), int(ctx.LITINT().getText()) )


    # Visit a parse tree produced by OPLangParser#staticfinal.
    def visitStaticfinal(self, ctx:OPLangParser.StaticfinalContext):
        #print("join")
        return not ctx.STATIC() == None, not ctx.FINAL() == None


    # Visit a parse tree produced by OPLangParser#identifierlist.
    def visitIdentifierlist(self, ctx:OPLangParser.IdentifierlistContext):
        #print(ctx.getChild(0).getText() )
        if ctx.ASSIGN():
            if ctx.getChildCount() == 3:
                return [(ctx.getChild(0).getText() , self.visit(ctx.expr()))]
            return [(ctx.getChild(0).getText() , self.visit(ctx.expr()))] + self.visit(ctx.identifierlist())
        if ctx.getChildCount() == 1:
            return [(ctx.getChild(0).getText(), None)]
        return [(ctx.getChild(0).getText(), None)] + self.visit(ctx.identifierlist() )
    # Visit a parse tree produced by OPLangParser#parameterdecl.
    def visitParameterdecl(self, ctx:OPLangParser.ParameterdeclContext):
        if ctx.reftype():
            return [Parameter(self.visit(ctx.reftype()), x[0]) for x in self.visit(ctx.identifierlist())]
        return [Parameter(self.visit(ctx.type_()), x[0] ) for x in self.visit(ctx.identifierlist())]


    # Visit a parse tree produced by OPLangParser#parameter.
    def visitParameter(self, ctx:OPLangParser.ParameterContext):
        #print("text", ctx.IDENTIFIER().getText())
        if ctx.reftype():
            return Parameter(self.visit(ctx.reftype()), ctx.IDENTIFIER().getText() )
        return Parameter(self.visit(ctx.type_()), ctx.IDENTIFIER().getText() )


    # Visit a parse tree produced by OPLangParser#listpara.
    def visitListpara(self, ctx:OPLangParser.ListparaContext):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.parameterdecl())
        return self.visit(ctx.parameterdecl()) + self.visit(ctx.listpara())

    # Visit a parse tree produced by OPLangParser#inclassdeclele.
    def visitInclassdeclele(self, ctx:OPLangParser.InclassdecleleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#inclassdecl.
    def visitInclassdecl(self, ctx:OPLangParser.InclassdeclContext):
        if ctx.getChildCount() == 1:
            return [self.visit(ctx.inclassdeclele() )]
        return [self.visit(ctx.inclassdeclele() )] + self.visit(ctx.inclassdecl() )


    # Visit a parse tree produced by OPLangParser#declaration.
    def visitDeclaration(self, ctx:OPLangParser.DeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#classdecl.
    def visitClassdecl(self, ctx:OPLangParser.ClassdeclContext):
        if ctx.IDENTIFIER(1):
            return ClassDecl(ctx.IDENTIFIER(0).getText(), ctx.IDENTIFIER(1).getText(), (self.visit(ctx.inclassdecl()) if ctx.inclassdecl() else []))
        return ClassDecl(ctx.IDENTIFIER(0).getText(), None, (self.visit(ctx.inclassdecl() ) if ctx.inclassdecl() else []) )

    # Visit a parse tree produced by OPLangParser#reflist.
    def visitReflist(self, ctx:OPLangParser.ReflistContext):
        if ctx.COMMA():
            return [[ctx.IDENTIFIER().getText(), self.visit(ctx.expr())]] + self.visit(ctx.reflist())
        return [[ctx.IDENTIFIER().getText(), self.visit(ctx.expr())]]

    # Visit a parse tree produced by OPLangParser#attdecl.
    def visitAttdecl(self, ctx:OPLangParser.AttdeclContext):
        if ctx.staticfinal():
            sta, fi = self.visit(ctx.staticfinal())
            return AttributeDecl(sta, fi , (self.visit(ctx.reftype()) if ctx.reftype() else self.visit(ctx.type_())) ,  [Attribute(x[0] , x[1]) for x in (self.visit(ctx.identifierlist()) if ctx.identifierlist() else self.visit(ctx.reflist()))])
        return AttributeDecl(False, False , (self.visit(ctx.reftype()) if ctx.reftype() else self.visit(ctx.type_())) ,  [Attribute(x[0] , x[1]) for x in (self.visit(ctx.identifierlist()) if ctx.identifierlist() else self.visit(ctx.reflist()))])

    def visitVardecl(self, ctx:OPLangParser.VardeclContext):
        if ctx.type_():
            return VariableDecl(True if ctx.FINAL() else False, self.visit(ctx.type_()), [Variable(x[0] , x[1]) for x in self.visit(ctx.identifierlist())])
        return VariableDecl(True if ctx.FINAL() else False, self.visit(ctx.reftype()), [Variable(x[0], x[1]) for x in self.visit(ctx.reflist())])

    # Visit a parse tree produced by OPLangParser#methoddecl.
    def visitMethoddecl(self, ctx:OPLangParser.MethoddeclContext):
        return MethodDecl(True if ctx.STATIC() else False, self.visit(ctx.returntype() ), ctx.IDENTIFIER().getText(), self.visit(ctx.listpara() ) if ctx.listpara() else [], self.visit(ctx.blockstmt() ) )

    # Visit a parse tree produced by OPLangParser#listconstructstmt.
    def visitListconstructstmt(self, ctx:OPLangParser.ListconstructstmtContext):
        if ctx.getChildCount() == 1:
            return [self.visit(ctx.constructblockstmt() )]
        return [self.visit(ctx.constructblockstmt() )] + self.visit(ctx.listconstructstmt())

    # Visit a parse tree produced by OPLangParser#constructblockstmt.
    def visitConstructblockstmt(self, ctx:OPLangParser.ConstructblockstmtContext):
        return self.visitChildren(ctx)

    def visitConstructblock(self, ctx:OPLangParser.ConstructblockContext):
        return BlockStatement((self.visit(ctx.listdecl()) if ctx.listdecl() else []), (self.visit(ctx.listconstructstmt()) if ctx.listconstructstmt() else []) )



    # Visit a parse tree produced by OPLangParser#constructordecl.
    def visitConstructordecl(self, ctx:OPLangParser.ConstructordeclContext):
        if ctx.listpara():
            return ConstructorDecl(ctx.IDENTIFIER(0).getText() , self.visit(ctx.listpara()), self.visit(ctx.blockstmt()) )
        if ctx.IDENTIFIER(1):
            return ConstructorDecl(ctx.IDENTIFIER(0).getText() , [Parameter(ClassType(ctx.IDENTIFIER(1).getText()), ctx.IDENTIFIER(2).getText())] , self.visit(ctx.blockstmt()) )
        return ConstructorDecl(ctx.IDENTIFIER(0).getText(), [], self.visit(ctx.blockstmt() ) )


    # Visit a parse tree produced by OPLangParser#destructordecl.
    def visitDestructordecl(self, ctx:OPLangParser.DestructordeclContext):
        return DestructorDecl(ctx.IDENTIFIER(), self.visit(ctx.blockstmt()) )


    # Visit a parse tree produced by OPLangParser#listexpr.
    def visitListexpr(self, ctx:OPLangParser.ListexprContext):
        if ctx.getChildCount() == 1 or ctx.LPAREN():
            return [self.visit(ctx.expr())]
        return [self.visit(ctx.expr())] + self.visit(ctx.listexpr() )


    # Visit a parse tree produced by OPLangParser#stringexpr.
    def visitStringexpr(self, ctx:OPLangParser.StringexprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#newexpr.
    def visitNewexpr(self, ctx:OPLangParser.NewexprContext):
        return ObjectCreation(ctx.IDENTIFIER().getText(), self.visit(ctx.listexpr() ) if ctx.listexpr() else [] )


    # Visit a parse tree produced by OPLangParser#expr.
    def visitExpr(self, ctx:OPLangParser.ExprContext):
        #print(ctx.getText())
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr()))
        return self.visit(ctx.expr0())

    # Visit a parse tree produced by OPLangParser#primaryexpr.
    def visitPrimaryexpr(self, ctx:OPLangParser.PrimaryexprContext):
        #print(ctx.getText())
        if ctx.THIS():
            return ThisExpression()
        if ctx.newexpr():
            return self.visit(ctx.newexpr())
        if ctx.LITSTRING():
            return StringLiteral(ctx.LITSTRING().getText() )
        if ctx.litnumber():
            return self.visit(ctx.litnumber())
        if ctx.litboolean():
            return self.visit(ctx.litboolean() )
        if ctx.arraylit():
            return self.visit(ctx.arraylit() )
        if ctx.IDENTIFIER():
            return Identifier(ctx.IDENTIFIER().getText())
        return NilLiteral()



    # Visit a parse tree produced by OPLangParser#postfitexprtail.
    def visitPostfitexprtail(self, ctx:OPLangParser.PostfitexprtailContext):
        if ctx.getChildCount() == 1:
            return [self.visit(ctx.repostfitexpr() )]
        return [self.visit(ctx.repostfitexpr() )] + self.visit(ctx.postfitexprtail() )

    # Visit a parse tree produced by OPLangParser#repostfitexpr.
    def visitRepostfitexpr(self, ctx:OPLangParser.RepostfitexprContext):
        if ctx.LBRACK():
            return ArrayAccess(self.visit(ctx.expr()))
        if ctx.getChildCount() == 2:
            return MemberAccess(ctx.IDENTIFIER().getText())
        return MethodCall(ctx.IDENTIFIER().getText(), (self.visit(ctx.listexpr()) if ctx.listexpr() else []) )

    # Visit a parse tree produced by OPLangParser#postfitexpr.
    def visitPostfitexpr(self, ctx:OPLangParser.PostfitexprContext):
        #print(str(self.visit(ctx.expr(0))))
        if ctx.getChildCount() == 3:
            return ParenthesizedExpression(self.visit(ctx.expr(0)))
        if ctx.LPAREN():
            if ctx.LBRACK():
                return PostfixExpression(self.visit(ctx.expr(0) ), [ArrayAccess(self.visit(ctx.expr(1)))] + (self.visit(ctx.postfitexprtail()) if ctx.postfitexprtail() else [] ))
            return PostfixExpression(self.visit(ctx.expr(0) ), self.visit(ctx.postfitexprtail()) if ctx.postfitexprtail() else [])
        if ctx.LBRACK():
            return PostfixExpression(self.visit(ctx.getChild(0) ), [ArrayAccess(self.visit(ctx.expr(0)))] + (self.visit(ctx.postfitexprtail()) if ctx.postfitexprtail() else []))
        return PostfixExpression(self.visit(ctx.getChild(0) ), self.visit(ctx.postfitexprtail()) if ctx.postfitexprtail() else [])


    # Visit a parse tree produced by OPLangParser#expr0.
    def visitExpr0(self, ctx:OPLangParser.Expr0Context):
        if ctx.getChildCount() == 1 :
            return self.visit(ctx.expr1(0))
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr0()))
        return BinaryOp(self.visit(ctx.expr1(0)), ctx.getChild(1).getText(), self.visit(ctx.expr1(1)))



    # Visit a parse tree produced by OPLangParser#expr1.
    def visitExpr1(self, ctx:OPLangParser.Expr1Context):
        if ctx.getChildCount() == 1 :
            return self.visit(ctx.exprbonus1(0))
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr1()))
        return BinaryOp(self.visit(ctx.exprbonus1(0)), ctx.getChild(1).getText(), self.visit(ctx.exprbonus1(1)) )


    # Visit a parse tree produced by OPLangParser#exprbonus1.
    def visitExprbonus1(self, ctx:OPLangParser.Exprbonus1Context):
        if ctx.getChildCount() == 1 :
            return self.visit(ctx.expr2() )
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.exprbonus1()))
        return BinaryOp(self.visit(ctx.exprbonus1()), ctx.getChild(1).getText(), self.visit(ctx.expr2()) )



    # Visit a parse tree produced by OPLangParser#expr2.
    def visitExpr2(self, ctx:OPLangParser.Expr2Context):
        if ctx.getChildCount() == 1 :
            return self.visit(ctx.expr3() )
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr2()))
        return BinaryOp(self.visit(ctx.expr2()), ctx.getChild(1).getText(), self.visit(ctx.expr3()) )


    # Visit a parse tree produced by OPLangParser#expr3.
    def visitExpr3(self, ctx:OPLangParser.Expr3Context):
        if ctx.getChildCount() == 1 :
            return self.visit(ctx.expr4() )
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr3()))
        return BinaryOp(self.visit(ctx.expr3()), ctx.getChild(1).getText(), self.visit(ctx.expr4()) )



    # Visit a parse tree produced by OPLangParser#expr4.
    def visitExpr4(self, ctx:OPLangParser.Expr4Context):
        if ctx.getChildCount() == 1 :
            return self.visit(ctx.exprbonus() )
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr4()))
        return BinaryOp(self.visit(ctx.expr4()), ctx.getChild(1).getText(), self.visit(ctx.exprbonus()) )



    # Visit a parse tree produced by OPLangParser#exprbonus.
    def visitExprbonus(self, ctx:OPLangParser.ExprbonusContext):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expr5() )
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.exprbonus()))
        return UnaryOp(ctx.getChild(0).getText(), self.visit(ctx.exprbonus()))



    # Visit a parse tree produced by OPLangParser#expr5.
    def visitExpr5(self, ctx:OPLangParser.Expr5Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expr6() )
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr5()))
        return UnaryOp(ctx.getChild(0).getText(), self.visit(ctx.expr5()) )

    # Visit a parse tree produced by OPLangParser#expr6.
    def visitExpr6(self, ctx:OPLangParser.Expr6Context):
        if ctx.expr7():
            return self.visit(ctx.expr7())
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr6()))
        return self.visit(ctx.postfitexprtail())



    # Visit a parse tree produced by OPLangParser#expr7.
    def visitExpr7(self, ctx:OPLangParser.Expr7Context):
        if ctx.getChildCount() == 1 :
            return self.visit(ctx.expr8() )
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr7()))
        return UnaryOp(self.visit(ctx.newexpr() ), self.visit(ctx.expr7() ))

    # Visit a parse tree produced by OPLangParser#expr8.
    def visitExpr8(self, ctx:OPLangParser.Expr8Context):
        if ctx.LPAREN():
            return ParenthesizedExpression(self.visit(ctx.expr8()))
        if ctx.primaryexpr():
            return self.visit(ctx.primaryexpr())
        return self.visit(ctx.postfitexpr() )


    # Visit a parse tree produced by OPLangParser#liststmt.
    def visitListstmt(self, ctx:OPLangParser.ListstmtContext):
        if ctx.getChildCount() == 1:
            return [self.visit(ctx.stmt())]
        return [self.visit(ctx.stmt())] + self.visit(ctx.liststmt() )

    # Visit a parse tree produced by OPLangParser#listdecl.
    def visitListdecl(self, ctx:OPLangParser.ListdeclContext):
        if ctx.getChildCount() == 1:
            return [self.visit(ctx.declaration())]
        return [self.visit(ctx.declaration())] + self.visit(ctx.listdecl() )


    # Visit a parse tree produced by OPLangParser#stmt.
    def visitStmt(self, ctx:OPLangParser.StmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#blockstmt.
    def visitBlockstmt(self, ctx:OPLangParser.BlockstmtContext):
        return BlockStatement((self.visit(ctx.listdecl()) if ctx.listdecl() else []), (self.visit(ctx.liststmt()) if ctx.liststmt() else []) )


    # Visit a parse tree produced by OPLangParser#lhs.
    def visitLhs(self, ctx:OPLangParser.LhsContext):
        if ctx.IDENTIFIER():
            return IdLHS(ctx.IDENTIFIER().getText() )
        return PostfixLHS(self.visit(ctx.postfitexpr()))

    # Visit a parse tree produced by OPLangParser#assignstmt.
    def visitAssignstmt(self, ctx:OPLangParser.AssignstmtContext):
        return AssignmentStatement(self.visit(ctx.lhs()), self.visit(ctx.expr()))


    # Visit a parse tree produced by OPLangParser#ifstmt.
    def visitIfstmt(self, ctx:OPLangParser.IfstmtContext):
        return IfStatement(self.visit(ctx.expr()), self.visit(ctx.stmt(0)), (self.visit(ctx.stmt(1)) if ctx.ELSE() else None))


    # Visit a parse tree produced by OPLangParser#forstmt.
    def visitForstmt(self, ctx:OPLangParser.ForstmtContext):
        return ForStatement(self.visit(ctx.scalarvar()), self.visit(ctx.expr(0)), ctx.getChild(4).getText(), self.visit(ctx.expr(1)), self.visit(ctx.stmt())  )


    # Visit a parse tree produced by OPLangParser#scalarvar.
    def visitScalarvar(self, ctx:OPLangParser.ScalarvarContext):
        return ctx.getText()


    # Visit a parse tree produced by OPLangParser#breakstmt.
    def visitBreakstmt(self, ctx:OPLangParser.BreakstmtContext):
        return BreakStatement()


    # Visit a parse tree produced by OPLangParser#continuestmt.
    def visitContinuestmt(self, ctx:OPLangParser.ContinuestmtContext):
        return ContinueStatement()


    # Visit a parse tree produced by OPLangParser#returnstmt.
    def visitReturnstmt(self, ctx:OPLangParser.ReturnstmtContext):
        return ReturnStatement(self.visit(ctx.expr()))


    # Visit a parse tree produced by OPLangParser#methodinvostmt.
    def visitMethodinvostmt(self, ctx:OPLangParser.MethodinvostmtContext):
        return MethodInvocationStatement(self.visit(ctx.postfitexpr()))
