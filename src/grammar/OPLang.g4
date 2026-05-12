grammar OPLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options{
	language=Python3;
}

program: (listclassdecl | ) EOF; // write for program rule here using vardecl and funcdecl
listclassdecl
    : classdecl listclassdecl
    | classdecl;
EXTENDS     : 'extends' ;
THEN        : 'then' ;
NIL         : 'nil' ;
NEW         : 'new' ;
CLASS       : 'class';
RETURN      : 'return' ;
THIS        : 'this' ;

CONTINUE    : 'continue' ;
FOR         : 'for' ;
DO          : 'do' ;
BREAK       : 'break' ;
DOWNTO      : 'downto' ;
TO          : 'to' ;

IF          : 'if' ;
ELSE        : 'else' ;

STATIC      : 'static';
FINAL       : 'final' ;

FALSE       : 'false' ;
TRUE        : 'true' ;

BOOLEAN     : 'boolean' ;
FLOAT       : 'float' ;
INT         : 'int' ;
STRING      : 'string' ;
VOID        : 'void' ;

IDENTIFIER  : [a-zA-Z_] [a-zA-Z0-9_]* ;

LPAREN  : '(' ;
RPAREN  : ')' ;
LBRACE  : '{' ;
RBRACE  : '}' ;
LBRACK  : '[' ;
RBRACK  : ']' ;

DQUOTE      : '"' ;
ASSIGN      : ':=' ;

STAR        : '*' ;
PLUS        : '+' ;
MINUS       : '-' ;
INTDIV      : '\\' ;
MOD         : '%' ;
COLON       : ':' ;
FLTDIV      : '/' ;

EQUAL       : '==' ;
NOTEQUAL    : '!=' ;
GT          : '>' ;
LT          : '<' ;
GTE         : '>=' ;
LTE         : '<=' ;

AND         : '&&' ;
OR          : '||' ;
NOT         : '!' ;

COMMA       : ',' ;
SEMI        : ';' ;
AMP         : '&' ;
CARET       : '^' ;
TIDLE       : '~' ;
DOT         : '.' ;

LITINT      : '0' | INTn;
LITFLOAT    : INTn FLTn | INTn FLTn? EXPn;
litnumber   : LITINT | LITFLOAT;
litboolean  : TRUE | FALSE ;
LITSTRING
    : DQUOTE (ESCAPE | ~[\\"\r\n])*? '\n'? DQUOTE {
        self.text = self.text[1:-1]
    };
WS : [ \t\r\n\f]+ -> skip ; // skip spaces, tabs

ERROR_CHAR: .;
ILLEGAL_ESCAPE: DQUOTE (ESCAPE | ~[\\"\r\n] )*? ('\\' ~[btnfr"\\]) {self.text = self.text[1:]};
UNCLOSE_STRING: DQUOTE (ESCAPE | ~[\\"\r\n] )*? [\r\n]+ ~["]*? EOF?{self.text = self.text[1:]}
              | DQUOTE (ESCAPE | ~[\\"\r\n] )*? EOF {self.text = self.text[1:]};
fragment ESCAPE
    : '\\' [btnfr"\\]
    ;

arraylit
    : LBRACE suparraylit RBRACE;

suparraylit
    : arraylittype COMMA suparraylit
    | arraylittype
    ;

arraylittype
    : expr
    ;

returnlist
    : expr COMMA returnlist
    | expr;

fragment CMTSTR
    : (~[\\\r\n] | LITSTRING)
    ;

CMT
    : '/*' .*? '*/'-> skip;

//CMT1: '/*' ('*/')*? EOF -> skip;

CMTL : '#' (~[\r\n] | LITSTRING)* -> skip;

fragment EXPn       : [eE][+-]?[0-9]+;
fragment INTn       : [0-9]+;
fragment FLTn       : DOT [0-9]*;

eletype
    : INT
    | FLOAT
    | BOOLEAN
    | STRING
    | IDENTIFIER;

//TYPE
//primitive type

//array type
type
    : INT
    | FLOAT
    | BOOLEAN
    | STRING
    | CLASS
    | IDENTIFIER
    | arraytype;

returntype
    : INT
    | FLOAT
    | BOOLEAN
    | STRING
    | VOID
    | IDENTIFIER
    | arraytype
    | reftype;

suptype
    : INT
    | FLOAT
    | BOOLEAN
    | STRING
    | IDENTIFIER
    | arraytype
    ;

returnele
    : litboolean
    | LITSTRING
    | litnumber
    | IDENTIFIER;

reftype
    : suptype AMP;

arraytype
    : eletype LBRACK LITINT RBRACK;

staticfinal
    : FINAL
    | STATIC
    | STATIC FINAL
    | FINAL STATIC
    ;

identifierlist
    : IDENTIFIER (ASSIGN expr | )
    | IDENTIFIER (ASSIGN expr | ) COMMA identifierlist;

parameterdecl
    : (reftype | type) identifierlist;

parameter
    : (reftype | type) IDENTIFIER;

listpara
    : parameterdecl
    | parameterdecl SEMI listpara
    ;
inclassdeclele
    : methoddecl
    | classdecl
    | attdecl
    | constructordecl
    | destructordecl
    ;
inclassdecl
    : inclassdeclele inclassdecl
    | inclassdeclele
    ;

declaration
    : classdecl
    | methoddecl
    | vardecl
    | constructordecl
    | destructordecl
    ;

classdecl
    : (staticfinal | ) CLASS IDENTIFIER (EXTENDS IDENTIFIER | ) LBRACE (inclassdecl | ) RBRACE
    ;

reflist
    : IDENTIFIER ASSIGN expr COMMA reflist
    | IDENTIFIER ASSIGN expr
    ;

attdecl                     //attribute declaration
    : (staticfinal | ) type identifierlist SEMI
    | (staticfinal | ) reftype reflist SEMI
    ;
vardecl                     //var declaration
    : (FINAL | ) type identifierlist SEMI
    | (FINAL | ) reftype reflist SEMI
    ;
methoddecl
    : (STATIC | ) returntype IDENTIFIER LPAREN (listpara | ) RPAREN blockstmt
    ;

listconstructstmt
    : constructblockstmt listconstructstmt
    | constructblockstmt;

constructblockstmt
    : constructblock
    | assignstmt
    | ifstmt
    | forstmt
    | breakstmt
    | continuestmt
    | methodinvostmt
    ;

constructblock
    : LBRACE (listdecl | ) (listconstructstmt |) RBRACE
    ;
constructordecl
    : IDENTIFIER LPAREN (IDENTIFIER IDENTIFIER | listpara | ) RPAREN blockstmt
    ;

destructordecl
    : TIDLE IDENTIFIER LPAREN RPAREN blockstmt;

listexpr
    : LPAREN expr RPAREN
    | expr COMMA listexpr
    | expr ;

stringexpr
    : stringexpr CARET stringexpr
    | postfitexpr
    | LITSTRING
    ;

newexpr
    : NEW IDENTIFIER LPAREN (listexpr | ) RPAREN;

expr
    : LPAREN expr RPAREN
    | expr0
    ;

primaryexpr
    : IDENTIFIER
    | THIS
    | newexpr
    | arraylit
    | NIL
    | LITSTRING
    | litnumber
    | litboolean
    ;

postfitexprtail
    : repostfitexpr postfitexprtail
    | repostfitexpr;

repostfitexpr
    : DOT IDENTIFIER (LPAREN (listexpr | ) RPAREN | )
    | LBRACK expr RBRACK
    ;

postfitexpr
    : (primaryexpr | LPAREN expr RPAREN) (LBRACK expr RBRACK| ) (postfitexprtail | )
    ;

/*
exprfloat
    : LPAREN exprfloat RPAREN
    | PLUS exprfloat
    | MINUS exprfloat
    | exprfloat PLUS exprfloat       //binary plus
    | exprfloat MINUS exprfloat      //binary minus
    | exprfloat STAR exprfloat       //binary minus
    | exprfloat FLTDIV exprfloat       //float div
    | IDENTIFIER
    | postfitexpr
    | NIL
    | litnumber
    ;

exprint
    : LPAREN exprint RPAREN
    | PLUS exprint               // unary plus
    | MINUS exprint              //unary negation
    | exprint PLUS exprint       //binary plus
    | exprint MINUS exprint      //binary minus
    | exprint STAR exprint       //binary mul
    | exprint INTDIV exprint     //int div
    | exprint MOD exprint        //mod
    | IDENTIFIER
    | LITINT
    | NIL
    | postfitexpr
    ;

boolexpr
    : LPAREN boolexpr RPAREN
    | NOT boolexpr
    | boolexpr AND boolexpr
    | boolexpr OR boolexpr
    | boolexpr (EQUAL | NOTEQUAL) boolexpr
    | postfitexpr
    | relationalexpr
    | IDENTIFIER
    | NIL
    | litboolean
    ;

relationalexpr
    : (exprint | postfitexpr) (EQUAL | NOTEQUAL) (exprint | postfitexpr)
    | postfitexpr (EQUAL | NOTEQUAL) postfitexpr
    | (exprint | exprfloat | postfitexpr) (GT | LT | GTE | LTE) (exprint | exprfloat | postfitexpr)
    ;
*/
expr0
    : LPAREN expr0 RPAREN
    | expr1 (LT | GT | LTE | GTE) expr1
    | expr1
    ;

expr1
    : LPAREN expr1 RPAREN
    | exprbonus1 (EQUAL | NOTEQUAL) exprbonus1
    | exprbonus1
    ;

exprbonus1
    : LPAREN exprbonus1 RPAREN
    | exprbonus1 (AND | OR) expr2
    | expr2
    ;

expr2
    : LPAREN expr2 RPAREN
    | expr2 (PLUS | MINUS) expr3
    | expr3
    ;

expr3
    : LPAREN expr3 RPAREN
    | expr3 (STAR | FLTDIV | INTDIV | MOD) expr4
    | expr4
    ;

expr4
    : LPAREN expr4 RPAREN
    | expr4 CARET exprbonus
    | exprbonus
    ;

exprbonus
    : LPAREN exprbonus RPAREN
    | NOT exprbonus
    | expr5
    ;

expr5
    : LPAREN expr5 RPAREN
    | (PLUS | MINUS) expr5
    | expr6
    ;

expr6
    : LPAREN expr6 RPAREN
    | postfitexprtail
    | expr7
    ;

expr7
    : LPAREN expr7 RPAREN
    | newexpr expr7
    | expr8
    ;

expr8
    : LPAREN expr8 RPAREN
    | primaryexpr
    | postfitexpr
    ;

liststmt
    : stmt liststmt
    | stmt;

listdecl
    : declaration listdecl
    | declaration;

stmt
    : blockstmt
    | assignstmt
    | ifstmt
    | forstmt
    | breakstmt
    | continuestmt
    | returnstmt
    | methodinvostmt
    ;
blockstmt
    : LBRACE (listdecl | )(liststmt | ) RBRACE;
lhs
    : IDENTIFIER | postfitexpr ;

assignstmt
    : lhs ASSIGN expr SEMI;

ifstmt
    : IF expr THEN stmt (ELSE stmt | );

forstmt
    : FOR scalarvar ASSIGN expr (TO | DOWNTO) expr DO stmt;

scalarvar
    : postfitexpr
    ;

breakstmt
    : BREAK SEMI
    ;

continuestmt
    : CONTINUE SEMI
    ;

returnstmt
    : RETURN expr SEMI;

methodinvostmt
    : postfitexpr SEMI
    ;
