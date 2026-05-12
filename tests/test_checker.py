from utils import Checker
import pytest

def test_001():
    """Test a valid program that should pass all checks"""
    source = """
class A {
    static int x;
}
class B extends A {
}
class Test {
    static void main() {
        B b;
        b.x := 1;   # IllegalMemberAccess
    }
}

"""
    expected = "Static checking passed"
    # Just check that it doesn't return an error
    assert Checker(source).check_from_source() == expected

def test_002():
    """Test redeclared variable error"""
    source = """
class A {
    int y;
}
class Test {
    static void main() {
        A.y := 2;   # IllegalMemberAccess
    }
}


"""
    expected = "Redeclared(Variable, x)"
    assert Checker(source).check_from_source() == expected

def test_003():
    """Test undeclared identifier error"""
    source = """
class A {
    final int x;
    A() {}
}
class B extends A {
    B() {
        x := 3;   # CannotAssignToConstant
    }
    static void main(){}
}

"""
    expected = "UndeclaredIdentifier(y)"
    assert Checker(source).check_from_source() == expected

def test_004():
    """Test type mismatch error"""
    source = """
class Test {
    static void main() {
        float[3] a := {1, 2.0, 3};
    }
}

"""
    expected = "TypeMismatchInStatement(VariableDecl(PrimitiveType(int), [Variable(x = StringLiteral('hello'))]))"
    assert Checker(source).check_from_source() == expected

def test_005():
    """Test break not in loop error"""
    source = """
class Test {
    void foo(float x) {}
    static void main() {
        this.foo(1);   # hợp lệ
    }

}
"""
    expected = "MustInLoop(BreakStatement())"
    assert Checker(source).check_from_source() == expected

def test_006():
    """Test cannot assign to constant error"""
    source = """
class Test {
    static void main() {
        final int x := 5;
        x := 10;
    }
}
"""
    expected = "CannotAssignToConstant(AssignmentStatement(IdLHS(x) := IntLiteral(10)))"
    assert Checker(source).check_from_source() == expected

def test_007():
    """Test illegal array literal error - alternative case"""
    source = """
class Test {
    static void main() {
        boolean[2] flags := {true, 42};
    }
}
"""
    expected = "IllegalArrayLiteral(ArrayLiteral({BoolLiteral(True), IntLiteral(42)}))"
    assert Checker(source).check_from_source() == expected

def test_008():
    """Test redeclared parameter error"""
    source = """
class Test {
    static void main(int x; int x) {
    }
}
"""
    expected = "Redeclared(Parameter, x)"
    assert Checker(source).check_from_source() == expected

def test_009():
    """Test redeclared method error"""
    source = """
class Test {
    static void foo() {}
    static void foo() {}
    static void main() {}
}
"""
    expected = "Redeclared(Method, foo)"
    assert Checker(source).check_from_source() == expected

def test_010():
    """Test redeclared class error"""
    source = """
class Test {}
class Test {}
"""
    expected = "Redeclared(Class, Test)"
    assert Checker(source).check_from_source() == expected

def test_011():
    """Test redeclared attribute error"""
    source = """
class Test {
    int x;
    int x;
    static void main() {}
}
"""
    expected = "Redeclared(Attribute, x)"
    assert Checker(source).check_from_source() == expected

def test_012():
    """Test redeclared constant error"""
    source = """
class Test {
    static void main() {
        final int x := 5;
        final int x := 10;
    }
}
"""
    expected = "Redeclared(Constant, x)"
    assert Checker(source).check_from_source() == expected

def test_013():
    """Test undeclared identifier in assignment"""
    source = """
class Test {
    static void main() {
        x := 5;
    }
}
"""
    expected = "UndeclaredIdentifier(x)"
    assert Checker(source).check_from_source() == expected

def test_014():
    """Test undeclared identifier in expression"""
    source = """
class Test {
    static void main() {
        int x := y * 2;
    }
}
"""
    expected = "UndeclaredIdentifier(y)"
    assert Checker(source).check_from_source() == expected

def test_015():
    """Test undeclared identifier in method call"""
    source = """
class Test {
    static void main() {
        this.foo();
    }
}
"""
    expected = "IllegalMemberAccess(ThisExpression(this))"
    assert Checker(source).check_from_source() == expected

def test_016():
    """Test undeclared identifier in for loop"""
    source = """
class Test {
    static void main() {
        int i;
        for i := Test.start to 10 do {}
    }
}
"""
    expected = "UndeclaredAttribute(start)"
    assert Checker(source).check_from_source() == expected

def test_017():
    """Test undeclared identifier in if condition"""
    source = """
class Test {
    static void main() {
        if flag then{}
    }
}
"""
    expected = "UndeclaredIdentifier(flag)"
    assert Checker(source).check_from_source() == expected

def test_018():
    """Test undeclared class in extends"""
    source = """
class Test extends Base {}
"""
    expected = "UndeclaredClass(Base)"
    assert Checker(source).check_from_source() == expected

def test_019():
    """Test undeclared class in new"""
    source = """
class Test {
    static void main() {
        Base obj := new Base();
    }
}
"""
    expected = "UndeclaredClass(Base)"
    assert Checker(source).check_from_source() == expected

def test_020():
    """Test undeclared class in type"""
    source = """
class Test {
    static void main() {
        Base obj;
    }
}
"""
    expected = "UndeclaredClass(Base)"
    assert Checker(source).check_from_source() == expected

def test_021():
    """Test undeclared class in static access"""
    source = """
class Test {
    static void main() {
        int x := Base.staticVar;
    }
}
"""
    expected = "UndeclaredIdentifier(Base)"
    assert Checker(source).check_from_source() == expected

def test_022():
    """Test undeclared class in method call"""
    source = """
class Test {
    static void main() {
        Base.staticMethod();
    }
}
"""
    expected = "UndeclaredIdentifier(Base)"
    assert Checker(source).check_from_source() == expected

def test_023():
    """Test undeclared attribute in instance access"""
    source = """
class Test {
    static void main() {
        Test obj := new Test();
        int x := obj.missingAttr;
    }
}
"""
    expected = "UndeclaredAttribute(missingAttr)"
    assert Checker(source).check_from_source() == expected

def test_024():
    """Test undeclared attribute in static access"""
    source = """
class Test {
    static void main() {
        int x := Test.missingAttr;
    }
}
"""
    expected = "UndeclaredAttribute(missingAttr)"
    assert Checker(source).check_from_source() == expected

def test_025():
    """Test undeclared attribute in assignment"""
    source = """
class Test {
    int attr;
    static void main() {
        Test obj := new Test();
        obj.missingAttr := 5;
    }
}
"""
    expected = "UndeclaredAttribute(missingAttr)"
    assert Checker(source).check_from_source() == expected

def test_026():
    """Test undeclared attribute in superclass"""
    source = """
class Base {}
class Test extends Base {
    static void main() {
        int x := Test.missingAttr;
    }
}
"""
    expected = "UndeclaredAttribute(missingAttr)"
    assert Checker(source).check_from_source() == expected

def test_027():
    """Test undeclared attribute in expression"""
    source = """
class Test {
    static void main() {
        int x := Test.missingAttr + 1;
    }
}
"""
    expected = "UndeclaredAttribute(missingAttr)"
    assert Checker(source).check_from_source() == expected

def test_028():
    """Test undeclared method in instance call"""
    source = """
class Test {
    static void main() {
        Test obj := new Test();
        obj.missingMethod();
    }
}
"""
    expected = "UndeclaredMethod(missingMethod)"
    assert Checker(source).check_from_source() == expected

def test_029():
    """Test undeclared method in static call"""
    source = """
class Test {
    static void main() {
        Test.missingMethod();
    }
}
"""
    expected = "UndeclaredMethod(missingMethod)"
    assert Checker(source).check_from_source() == expected

def test_030():
    """Test undeclared method in superclass"""
    source = """
class Base {}
class Test extends Base {
    static void main() {
        Base.missingMethod();
    }
}
"""
    expected = "UndeclaredMethod(missingMethod)"
    assert Checker(source).check_from_source() == expected

def test_031():
    """Test undeclared method with args"""
    source = """
class Test {
    static void main() {
        Test.missingMethod(1, 2);
    }
}
"""
    expected = "UndeclaredMethod(missingMethod)"
    assert Checker(source).check_from_source() == expected

def test_032():
    """Test undeclared method in expression"""
    source = """
class Test {
    static void main() {
        int x := Test.missingMethod();
    }
}
"""
    expected = "UndeclaredMethod(missingMethod)"
    assert Checker(source).check_from_source() == expected

def test_033():
    """Test cannot assign to constant attribute"""
    source = """
class Test {
    final int x := 5;
    static void main() {
        Test obj := new Test();
        obj.x := 10;
    }
}
"""
    expected = "CannotAssignToConstant(AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(obj).x)) := IntLiteral(10)))"
    assert Checker(source).check_from_source() == expected

def test_034():
    """Test cannot assign to constant in loop"""
    source = """
class Test {
    static void main() {
        final int x := 5;
        int i;
        for i := 1 to 10 do {
            x := 10;
        }
    }
}
"""
    expected = "CannotAssignToConstant(AssignmentStatement(IdLHS(x) := IntLiteral(10)))"
    assert Checker(source).check_from_source() == expected

def test_035():
    """Test cannot assign to constant parameter - but params are not final, assuming not applicable, skip or adjust"""
    source = """
class Test {
    static void foo(int x) {
        x := 10;
    }
    static void main() {}
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_036():
    """Test cannot assign to constant in if"""
    source = """
class Test {
    static void main() {
        final int x := 5;
        if true then {
            x := 10;
        }
    }
}
"""
    expected = "CannotAssignToConstant(AssignmentStatement(IdLHS(x) := IntLiteral(10)))"
    assert Checker(source).check_from_source() == expected

def test_037():
    """Test cannot assign to constant array element"""
    source = """
class Test {
    static void main() {
        final int[2] a := {1,2};
        a[0] := 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_038():
    """Test type mismatch in assignment statement"""
    source = """
class Test {
    static void main() {
        int x := true;
    }
}
"""
    expected = "TypeMismatchInStatement(VariableDecl(PrimitiveType(int), [Variable(x = BoolLiteral(True))]))"
    assert Checker(source).check_from_source() == expected

def test_039():
    """Test type mismatch in return statement"""
    source = """
class Test {
    static int foo() {
        return "string";
    }
    static void main() {}
}
"""
    expected = "TypeMismatchInStatement(ReturnStatement(return StringLiteral('string')))"
    assert Checker(source).check_from_source() == expected

def test_040():
    """Test type mismatch in for init"""
    source = """
class Test {
    static void main() {
        int i;
        for i := "start" to 10 do {}
    }
}
"""
    expected = "TypeMismatchInStatement(ForStatement(for i := StringLiteral('start') to IntLiteral(10) do BlockStatement(stmts=[])))"
    assert Checker(source).check_from_source() == expected

def test_041():
    """Test type mismatch in if condition"""
    source = """
class Test {
    static void main() {
        if 5 then{}
    }
}
"""
    expected = "TypeMismatchInStatement(IfStatement(if IntLiteral(5) then BlockStatement(stmts=[])))"
    assert Checker(source).check_from_source() == expected

def test_042():
    """Test type mismatch in method call args"""
    source = """
class Test {
    static void foo(int x) {}
    static void main() {
        Test.foo("string");
    }
}
"""
    expected = "TypeMismatchInStatement(MethodInvocationStatement(PostfixExpression(Identifier(Test).foo(StringLiteral('string')))))"
    assert Checker(source).check_from_source() == expected

def test_043():
    """Test type mismatch in binary op"""
    source = """
class Test {
    static void main() {
        int x := 5 + true;
    }
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(IntLiteral(5), +, BoolLiteral(True)))"
    assert Checker(source).check_from_source() == expected

def test_044():
    """Test type mismatch in unary op"""
    source = """
class Test {
    static void main() {
        boolean b := -true;
    }
}
"""
    expected = "TypeMismatchInExpression(UnaryOp(-, BoolLiteral(True)))"
    assert Checker(source).check_from_source() == expected

def test_045():
    """Test type mismatch in array access"""
    source = """
class Test {
    static void main() {
        int[2] a := {1,2};
        int x := a["index"];
    }
}
"""
    expected = "TypeMismatchInExpression([StringLiteral('index')])"
    assert Checker(source).check_from_source() == expected

def test_046():
    """Test type mismatch in object creation args"""
    source = """
class Base {
    Base(int x) {}
}
class Test {
    static void main() {
        Base obj := new Base("string");
    }
}
"""
    expected = "TypeMismatchInExpression(ObjectCreation(new Base(StringLiteral('string'))))"
    assert Checker(source).check_from_source() == expected

def test_047():
    """Test type mismatch in member access type"""
    source = """
class Test {
    static void main() {
        string s := "hello";
        int len := s.length + true;
    }
}
"""
    expected = "TypeMismatchInExpression(.length)"
    assert Checker(source).check_from_source() == expected

def test_048():
    """Test type mismatch in constant decl"""
    source = """
class Test {
    static void main() {
        final int x := "string";
    }
}
"""
    expected = "TypeMismatchInConstant(VariableDecl(final PrimitiveType(int), [Variable(x = StringLiteral('string'))]))"
    assert Checker(source).check_from_source() == expected

def test_049():
    """Test type mismatch in constant array"""
    source = """
class Test {
    static void main() {
        final int[2] a := {1, "2"};
    }
}
"""
    expected = "IllegalArrayLiteral(ArrayLiteral({IntLiteral(1), StringLiteral('2')}))"
    assert Checker(source).check_from_source() == expected

def test_050():
    """Test type mismatch in constant float"""
    source = """
class Test {
    static void main() {
        final float f := 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_051():
    """Type mismatch in boolean assignment"""
    source = """
class Test {
    static void main() {
        boolean b := 10;
    }
}
"""
    expected = "TypeMismatchInStatement(VariableDecl(PrimitiveType(boolean), [Variable(b = IntLiteral(10))]))"
    assert Checker(source).check_from_source() == expected


def test_052():
    """Undeclared method in nested block"""
    source = """
class Test {
    static void main() {
        {
            this.callMe();
        }
    }
}
"""
    expected = "IllegalMemberAccess(ThisExpression(this))"
    assert Checker(source).check_from_source() == expected


def test_053():
    """Illegal array literal with mixed numeric types"""
    source = """
class Test {
    static void main() {
        float[3] a := {1, 2.5, 3};
    }
}
"""
    expected = "IllegalArrayLiteral(ArrayLiteral({IntLiteral(1), FloatLiteral(2.5), IntLiteral(3)}))"
    assert Checker(source).check_from_source() == expected


def test_054():
    """Redeclared local variable inside inner block"""
    source = """
class Test {
    static void main() {
        int x := 5;
        {
            int x := 10;
            int x := 20;
        }
    }
}
"""
    expected = "Redeclared(Variable, x)"
    assert Checker(source).check_from_source() == expected


def test_055():
    """Constant assignment inside nested if"""
    source = """
class Test {
    static void main() {
        final int x := 9;
        if true then {
            if true then {
                x := 99;
            }
        }
    }
}
"""
    expected = "CannotAssignToConstant(AssignmentStatement(IdLHS(x) := IntLiteral(99)))"
    assert Checker(source).check_from_source() == expected


def test_056():
    """Illegal constant expression: using parameter"""
    source = """
class Test {
    static void foo(int p) {
        final int x := p;
    }
    static void main() {}
}
"""
    expected = "IllegalConstantExpression(Identifier(p))"
    assert Checker(source).check_from_source() == expected


def test_057():
    """Method call on primitive type"""
    source = """
class Test {
    static void main() {
        int x := 10;
        x.toString();
    }
}
"""
    expected = "TypeMismatchInStatement(MethodInvocationStatement(PostfixExpression(Identifier(x).toString())))"
    assert Checker(source).check_from_source() == expected


def test_058():
    """Array index not integer"""
    source = """
class Test {
    static void main() {
        int[2] a := {1,2};
        int x := a[true];
    }
}
"""
    expected = "TypeMismatchInExpression([BoolLiteral(True)])"
    assert Checker(source).check_from_source() == expected


def test_059():
    """Wrong number of arguments in method call"""
    source = """
class Test {
    static void foo(int x; int y) {}
    static void main() {
        Test.foo(1);
    }
}
"""
    expected = "TypeMismatchInStatement(MethodInvocationStatement(PostfixExpression(Identifier(Test).foo(IntLiteral(1)))))"
    assert Checker(source).check_from_source() == expected


def test_060():
    """Illegal member access: static via instance"""
    source = """
class Test {
    static int x;
    static void main() {
        Test t := new Test();
        int a := t.x;
    }
}
"""
    expected = "IllegalMemberAccess(.x)"
    assert Checker(source).check_from_source() == expected


def test_061():
    """Use of attribute before declaration (allowed but undeclared name referenced)"""
    source = """
class Test {
    static void main() {
        int x := value + 10;
    }
    int value := 3;
}
"""
    expected = "UndeclaredIdentifier(value)"
    assert Checker(source).check_from_source() == expected


def test_062():
    """Type mismatch: return float in int method"""
    source = """
class Test {
    static int foo() {
        return 3.14;
    }
    static void main() {}
}
"""
    expected = "TypeMismatchInStatement(ReturnStatement(return FloatLiteral(3.14)))"
    assert Checker(source).check_from_source() == expected


def test_063():
    """Undeclared class in variable type"""
    source = """
class Test {
    static void main() {
        Unknown a;
    }
}
"""
    expected = "UndeclaredClass(Unknown)"
    assert Checker(source).check_from_source() == expected


def test_064():
    """Illegal array literal: object + int"""
    source = """
class A {}
class Test {
    static void main() {
        A[2] arr := {new A(), 10};
    }
}
"""
    expected = "IllegalArrayLiteral(ArrayLiteral({ObjectCreation(new A()), IntLiteral(10)}))"
    assert Checker(source).check_from_source() == expected


def test_065():
    """Redeclared attribute in inherited class (Valid)"""
    source = """
class A {
    int x;
}
class B extends A {
    int x;
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_066():
    """Illegal constant expression: calling static method"""
    source = """
class Test {
    static int foo() { return 1; }
    final int x := Test.foo();
}
"""
    expected = "IllegalConstantExpression(PostfixExpression(Identifier(Test).foo()))"
    assert Checker(source).check_from_source() == expected


def test_067():
    """Shadowing parameters is allowed, but redeclaring twice is not"""
    source = """
class Test {
    static void foo(int a) {
        int a := 10;
        int a := 20;
    }
}
"""
    expected = "Redeclared(Variable, a)"
    assert Checker(source).check_from_source() == expected


def test_068():
    """Break in nested block not inside loop"""
    source = """
class Test {
    static void main() {
        {
            {
                break;
            }
        }
    }
}
"""
    expected = "MustInLoop(BreakStatement())"
    assert Checker(source).check_from_source() == expected


def test_069():
    """Continue outside loop inside method"""
    source = """
class Test {
    static void foo() {
        continue;
    }
    static void main() {}
}
"""
    expected = "MustInLoop(ContinueStatement())"
    assert Checker(source).check_from_source() == expected


def test_070():
    """Return type mismatch: returning object in int method"""
    source = """
class A {}
class Test {
    static int foo() {
        return new A();
    }
}
"""
    expected = "TypeMismatchInStatement(ReturnStatement(return ObjectCreation(new A())))"
    assert Checker(source).check_from_source() == expected


def test_071():
    """Valid: nested loops with break correctly used"""
    source = """
class Test {
    static void main() {
        int i;
        for i := 0 to 5 do {
            int j;
            for j := 0 to 5 do {
                if j == 2 then break;
            }
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_072():
    """Type mismatch: using string in arithmetic"""
    source = """
class Test {
    static void main() {
        int x := 1 + "a";
    }
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(IntLiteral(1), +, StringLiteral('a')))"
    assert Checker(source).check_from_source() == expected


def test_073():
    """Constant array with invalid element"""
    source = """
class Test {
    static void main() {
        final boolean[2] a := {true, 0};
    }
}
"""
    expected = "IllegalArrayLiteral(ArrayLiteral({BoolLiteral(True), IntLiteral(0)}))"
    assert Checker(source).check_from_source() == expected


def test_074():
    """Illegal member access: instance method via class"""
    source = """
class A {
    void foo() {}
}
class Test {
    static void main() {
        A.foo();
    }
}
"""
    expected = "IllegalMemberAccess(.foo())"
    assert Checker(source).check_from_source() == expected


def test_075():
    """Type mismatch in unary op: not boolean"""
    source = """
class Test {
    static void main() {
        boolean b := !5;
    }
}
"""
    expected = "TypeMismatchInExpression(UnaryOp(!, IntLiteral(5)))"
    assert Checker(source).check_from_source() == expected

def test_076():
    """Return missing in non-void method"""
    source = """
class Test {
    static int foo() {
        int x := 10;
    }
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_077():
    """Undeclared identifier inside binary operation"""
    source = """
class Test {
    static void main() {
        int x := 1 + unknown;
    }
}
"""
    expected = "UndeclaredIdentifier(unknown)"
    assert Checker(source).check_from_source() == expected


def test_078():
    """Illegal use of this in static method"""
    source = """
class Test {
    static void main() {
        int x := this.value;
    }
}
"""
    expected = "IllegalMemberAccess(ThisExpression(this))"
    assert Checker(source).check_from_source() == expected


def test_079():
    """Redeclared method in subclass"""
    source = """
class A {
    void foo() {}
}
class B extends A {
    void foo() {}
    void foo() {}
}
"""
    expected = "Redeclared(Method, foo)"
    assert Checker(source).check_from_source() == expected


def test_080():
    """Undeclared attribute in inherited class"""
    source = """
class A {}
class B extends A {
    void test() {
        int x := this.notExist;
    }
}
"""
    expected = "UndeclaredAttribute(notExist)"
    assert Checker(source).check_from_source() == expected


def test_081():
    """Illegal constant: non-literal expression"""
    source = """
class Test {
    static void main() {
        final int x := 3 + 4 + y;
    }
}
"""
    expected = "UndeclaredIdentifier(y)"
    assert Checker(source).check_from_source() == expected


def test_082():
    """Array assignment incompatible types"""
    source = """
class Test {
    static void main() {
        int[2] a := {1,2};
        float[2] b := {1.1,2.2};
        a := b;
    }
}
"""
    expected = "TypeMismatchInStatement(AssignmentStatement(IdLHS(a) := Identifier(b)))"
    assert Checker(source).check_from_source() == expected


def test_083():
    """Accessing attribute on array type"""
    source = """
class Test {
    static void main() {
        int[2] a := {1,2};
        int x := a.length;
    }
}
"""
    expected = "TypeMismatchInExpression(.length)"
    assert Checker(source).check_from_source() == expected


def test_084():
    """Call constructor with wrong arguments"""
    source = """
class A {
    A(int x; int y) {}
}
class Test {
    static void main() {
        A obj := new A(1);
    }
}
"""
    expected = "TypeMismatchInExpression(ObjectCreation(new A(IntLiteral(1))))"
    assert Checker(source).check_from_source() == expected


def test_085():
    """Using class name as expression"""
    source = """
class Test {
    static void main() {
        int x := Test + 3;
    }
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(Identifier(Test), +, IntLiteral(3)))"
    assert Checker(source).check_from_source() == expected


def test_086():
    """Valid: accessing inherited static method"""
    source = """
class A {
    static int foo() { return 5; }
}
class B extends A {
    static void main() {
        int x := B.foo();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_087():
    """Undeclared method from superclass reference"""
    source = """
class A {}
class B extends A {
    static void main() {
        A a := new A();
        a.func();
    }
}
"""
    expected = "UndeclaredMethod(func)"
    assert Checker(source).check_from_source() == expected


def test_088():
    """Illegal member access: private-like behavior"""
    source = """
class A {
    int secret;
}
class B {
    static void main() {
        A a := new A();
        int x := a.secret;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_089():
    """Break inside if inside for (valid)"""
    source = """
class Test {
    static void main() {
        int i;
        for i := 0 to 10 do {
            if true then break;
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_090():
    """Type mismatch in logical operator"""
    source = """
class Test {
    static void main() {
        boolean b := 1 && true;
    }
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(IntLiteral(1), &&, BoolLiteral(True)))"
    assert Checker(source).check_from_source() == expected


def test_091():
    """Illegal array index: float index"""
    source = """
class Test {
    static void main() {
        int[3] a := {1,2,3};
        int x := a[1.5];
    }
}
"""
    expected = "TypeMismatchInExpression([FloatLiteral(1.5)])"
    assert Checker(source).check_from_source() == expected


def test_092():
    """Valid: using class attributes properly"""
    source = """
class A {
    static int v := 5;
}
class Test {
    static void main() {
        int x := A.v;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_093():
    """Multiple redeclared local variables"""
    source = """
class Test {
    static void main() {
        int a := 1;
        int b := 2;
        int a := 3;
    }
}
"""
    expected = "Redeclared(Variable, a)"
    assert Checker(source).check_from_source() == expected


def test_094():
    """Invalid unary boolean op"""
    source = """
class Test {
    static void main() {
        int x := !10;
    }
}
"""
    expected = "TypeMismatchInExpression(UnaryOp(!, IntLiteral(10)))"
    assert Checker(source).check_from_source() == expected


def test_095():
    """Undeclared class in constructor call"""
    source = """
class Test {
    static void main() {
        Unknown u := new Unknown();
    }
}
"""
    expected = "UndeclaredClass(Unknown)"
    assert Checker(source).check_from_source() == expected


def test_096():
    """Assigning wrong type to array element"""
    source = """
class Test {
    static void main() {
        int[2] a := {1,2};
        a[0] := "x";
    }
}
"""
    expected = "TypeMismatchInStatement(AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(a)[IntLiteral(0)])) := StringLiteral('x')))"
    assert Checker(source).check_from_source() == expected


def test_097():
    """Using constructor as method"""
    source = """
class A {
    A() {}
}
class Test {
    static void main() {
        int x := new A();
    }
}
"""
    expected = "TypeMismatchInStatement(VariableDecl(PrimitiveType(int), [Variable(x = ObjectCreation(new A()))]))"
    assert Checker(source).check_from_source() == expected


def test_098():
    """Valid: multi-level inheritance attribute access"""
    source = """
class A {
    int x := 1;
}
class B extends A {}
class C extends B {
    static void main() {
        C c := new C();
        int v := c.x;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_099():
    """Illegal constant expression: using array element"""
    source = """
class Test {
    final int[2] arr := {1,2};
    final int x := this.arr[0];
}
"""
    expected = "IllegalConstantExpression(PostfixExpression(ThisExpression(this).arr[IntLiteral(0)]))"
    assert Checker(source).check_from_source() == expected


def test_100():
    """Type mismatch: using object in arithmetic"""
    source = """
class A {}
class Test {
    static void main() {
        A a := new A();
        int x := a + 5;
    }
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(Identifier(a), +, IntLiteral(5)))"
    assert Checker(source).check_from_source() == expected

def test_101():
    """Undeclared attribute inside complex expression"""
    source = """
class Test {
    static void main() {
        int x := 1 + this.value * 3;
    }
}
"""
    expected = "IllegalMemberAccess(ThisExpression(this))"
    assert Checker(source).check_from_source() == expected


def test_102():
    source = """
class A {}
class Test {
    final A obj := new A();
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_103():
    """Type mismatch: array compared with int"""
    source = """
class Test {
    static void main() {
        int[3] a := {1,2,3};
        boolean result := a == 1;
    }
}
"""
    expected = "TypeMismatchInExpression(BinaryOp(Identifier(a), ==, IntLiteral(1)))"
    assert Checker(source).check_from_source() == expected


def test_104():
    """Illegal use of this in static method"""
    source = """
class Test {
    int x := 0;
    static void main() {
        this.x := 5;
    }
}
"""
    expected = "IllegalMemberAccess(ThisExpression(this))"
    assert Checker(source).check_from_source() == expected


def test_105():
    """Accessing static method via instance"""
    source = """
class A {
    static int foo() { return 1; }
}
class Test {
    static void main() {
        A a := new A();
        int x := a.foo();
    }
}
"""
    expected = "IllegalMemberAccess(.foo())"
    assert Checker(source).check_from_source() == expected


def test_106():
    """Invalid array literal length"""
    source = """
class Test {
    static void main() {
        int[4] a := {1,2,3};
    }
}
"""
    expected = "TypeMismatchInStatement(VariableDecl(ArrayType(PrimitiveType(int)[4]), [Variable(a = ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3)}))]))"
    assert Checker(source).check_from_source() == expected


def test_107():
    """Method call returns void but used in expression"""
    source = """
class Test {
    static void print() {}
    static void main() {
        int x := Test.print();
    }
}
"""
    expected = "TypeMismatchInExpression(PostfixExpression(Identifier(Test).print()))"
    assert Checker(source).check_from_source() == expected


def test_108():
    """Valid: correct complex nested arithmetic"""
    source = """
class Test {
    static void main() {
        int a := 1;
        int b := 2;
        int c := (a + b) * (a + 3);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_109():
    """Illegal: using float in for loop"""
    source = """
class Test {
    static void main() {
        float f := 0.0;
        for f := 0 to 10 do {}
    }
}
"""
    expected = "TypeMismatchInStatement(ForStatement(for f := IntLiteral(0) to IntLiteral(10) do BlockStatement(stmts=[])))"
    assert Checker(source).check_from_source() == expected


def test_110():
    """Accessing attribute of non-object expression"""
    source = """
class Test {
    static void main() {
        int x := (1 + 2).value;
    }
}
"""
    expected = "TypeMismatchInExpression(.value)"
    assert Checker(source).check_from_source() == expected




