from utils import Parser

# ========================================
# A. Valid grammar structures (001–040)
# ========================================

def test_001_empty_class():
    """Empty class"""
    source = """class A {}"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_002_class_inheritance():
    """Class with inheritance"""
    source = """class B extends A {}"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_003_class_with_attribute():
    """Class with primitive attribute"""
    source = """class A { int x; }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_004_class_with_multiple_attributes():
    """Class with multiple attributes"""
    source = """class A { int x; float y; boolean z; }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_005_class_with_method_no_params():
    """Class with method (no params)"""
    source = """class A { void foo(){} }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_006_class_with_method_with_params():
    """Class with method (with params)"""
    source = """class A { int add(int a; int b) { return a + b; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_007_class_with_static_attribute():
    """Class with static attribute"""
    source = """class A { static int count; }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_008_class_with_static_method():
    """Class with static method"""
    source = """class A { static void foo(){} }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_009_class_with_final_attribute():
    """Class with final attribute (immutable)"""
    source = """class A { final int ID := 1; }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_010_class_with_constructor_default():
    """Class with default constructor"""
    source = """class A { A(){} }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_011_class_with_copy_constructor():
    """Class with copy constructor"""
    source = """class A { A(A other){} }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_012_class_with_user_constructor():
    """Class with user-defined constructor (params separated by ;)"""
    source = """class A { A(int x; float y) { this.x := x; this.y := y; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_013_class_with_destructor():
    """Class with destructor (~Name)"""
    source = """class A { ~A(){} }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_014_method_overloading_different_params():
    """Method overloading (two methods with same name but different params) - allowed at parser level"""
    source = """class A { int foo(int x){ return x; } float foo(float y){ return y; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_015_method_with_reference_param():
    """Method with reference parameters (note '&' after type)"""
    source = """class A { static void swap(int & a; int & b) { int temp := a; a := b; b := temp; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_016_void_method_with_return_expr():
    """Void method containing a return expression (syntax allowed; semantic check later)"""
    source = """class A { void foo(){ return 0; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_017_method_call_inside_class_this():
    """Instance method call using this"""
    source = """class A { void foo(){} void bar(){ this.foo(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_018_static_method_call_by_class():
    """Static method call by ClassName.method()"""
    source = """class A { static void foo(){} void bar(){ A.foo(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_019_attribute_access_instance():
    """Instance attribute access this.x"""
    source = """class A { int x; void foo(){ this.x := 1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_020_attribute_access_static():
    """Static attribute access A.y"""
    source = """class A { static int y; void foo(){ A.y := 5; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_021_local_variable_declaration_in_block():
    """Local variable declaration inside method block"""
    source = """class A { void main(){ int x; float f; boolean b; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_022_assignment_statement_basic():
    """Simple assignment inside method"""
    source = """class A { void main(){ int x; x := 10; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_023_if_single_statement_then():
    """If with single statement after then"""
    source = """class A { void main(){ if x > 0 then x := 1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_024_if_else_statements():
    """If-else with single statements"""
    source = """class A { void main(){ if x > 0 then x := 1; else x := 2; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_025_for_loop_basic_to():
    """For loop using to clause"""
    source = """class A { void main(){ for i := 1 to 3 do io.writeIntLn(i); } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_026_for_loop_basic_downto():
    """For loop using downto clause"""
    source = """class A { void main(){ for i := 3 downto 1 do io.writeIntLn(i); } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_027_for_with_break_continue_in_body():
    """For loop with break and continue inside"""
    source = """class A { void main(){ for i := 0 to 10 do { if i == 5 then break; else continue; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_028_nested_blocks_multiple_levels():
    """Nested blocks inside method"""
    source = """class A { void main(){ { { { int x; x := 1; } } } } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_029_empty_block_statement():
    """Explicit empty block {} inside method"""
    source = """class A { void main(){ {} } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_030_empty_blocks_in_if_else():
    """Empty blocks as if/else branches"""
    source = """class A { void main(){ if flag then {} else {} } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_031_array_declaration_with_size():
    """Array declaration with explicit size (integer literal)"""
    source = """class A { int[5] arr; void main(){ arr[0] := 1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_032_array_literal_assignment_values():
    """Array literal with explicit values assigned at declaration"""
    source = """class A { void main(){ int[3] a := {1,2,3}; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_033_array_literal_empty_allowed_when_size_zero():
    """Array literal empty with declared size 0"""
    source = """class A { void main(){ int[0] a := {}; } }"""
    expected = "Error on line 1 col 36: }"
    assert Parser(source).parse() == expected

def test_034_string_concatenation_operator():
    """String concatenation using ^ operator"""
    source = """class A { void main(){ string s := "a" ^ "b"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_035_arithmetic_expression_precedence():
    """Arithmetic expr demonstrating precedence and parentheses"""
    source = """class A { void main(){ int x := (1 + 2) * (3 - 4) \\ 2; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_036_logical_and_relational_expression():
    """Combined logical and relational expression"""
    source = """class A { void main(){ boolean b := (a < b) && (!c || d); } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_037_method_return_reference_type():
    """Method returning reference type syntax (int & foo())"""
    source = """class A { int & getRef(int & x) { return x; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_038_new_object_creation_variants():
    """new Class(), new Class(arg), new Class(obj) (copy constructor)"""
    source = """class R {
        R(){}
        R(R other){}
        R(int x){} }
        class Test {
            void main(){
                R a := new R();
                R b := new R(a);
                R c := new R(1);
                } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_039_member_access_and_method_invocation():
    """Access chain: obj.field, obj.method() and static access Class.field"""
    source = """class C { int x; static int y; int f(){ return 1; } } class U { void main(){ C c; c.x := 1; C.y := 2; c.f(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_040_constructor_chaining_this_call():
    """Constructor chaining: this(...) call in constructor signature style (syntax form)"""
    source = """class P { P(int x; int y){} P(int x){ this(x,0); } }"""
    expected = "Error on line 1 col 42: ("
    assert Parser(source).parse() == expected


# ========================================
# B. Syntax errors & error recovery (041–070)
# ========================================

def test_041_error_missing_class_body():
    """Missing class body (EOF after class name)"""
    source = """class X"""
    expected = "Error on line 1 col 7: <EOF>"
    assert Parser(source).parse() == expected


def test_042_error_unclosed_class_brace():
    """Unclosed class body: missing }"""
    source = """class A { int x; """
    expected = "Error on line 1 col 17: <EOF>"
    assert Parser(source).parse() == expected


def test_043_error_missing_method_body_brace():
    """Method header without body (missing block)"""
    source = """class A { void foo(); }"""
    expected = "Error on line 1 col 20: ;"
    assert Parser(source).parse() == expected


def test_044_error_missing_rparen_in_method_decl():
    """Missing ')' in method declaration"""
    source = """class A { void foo(int x { } }"""
    expected = "Error on line 1 col 25: {"
    assert Parser(source).parse() == expected


def test_045_error_missing_semicolon_statement():
    """Missing semicolon after assignment in statement"""
    source = """class A { void main(){ int x := 5 } }"""
    expected = "Error on line 1 col 34: }"
    assert Parser(source).parse() == expected


def test_046_error_missing_then_in_if():
    """Missing 'then' in if"""
    source = """class A { void main(){ if x > 0 x := 1; } }"""
    expected = "Error on line 1 col 32: x"
    assert Parser(source).parse() == expected


def test_047_error_missing_do_in_for():
    """Missing 'do' in for"""
    source = """class A { void main(){ for i := 1 to 10 { } } }"""
    expected = "Error on line 1 col 40: {"
    assert Parser(source).parse() == expected


def test_048_error_unclosed_string_literal():
    """Unclosed string detected by lexer"""
    source = """class A { void main(){ string s := "abc } }"""
    expected = "Unclosed String: abc } }"
    assert Parser(source).parse() == expected


def test_049_error_illegal_escape_in_string():
    """Illegal escape sequence in string"""
    source = """class A { void main(){ string s := "abc\\q"; } }"""
    expected = "Illegal Escape In String: abc\\q"
    assert Parser(source).parse() == expected


def test_050_error_unknown_token():
    """Unknown token/illegal character (e.g. $)"""
    source = """class A { void main(){ $ } }"""
    expected = "Error Token $"
    assert Parser(source).parse() == expected


def test_051_error_wrong_for_syntax_missing_assign():
    """For with wrong syntax (missing :=)"""
    source = """class A { void main(){ for i 1 to 10 do {} } }"""
    expected = "Error on line 1 col 29: 1"
    assert Parser(source).parse() == expected


def test_052():
    """Return incomplete (no expression)"""
    source = """class A { int foo(){ return ; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_053_error_incorrect_array_declaration_missing_bracket():
    """Array declaration missing ']'"""
    source = """class A { void main(){ int[3 a; } }"""
    expected = "Error on line 1 col 29: a"
    assert Parser(source).parse() == expected


def test_054_error_nested_unclosed_block():
    """Unclosed nested block inside method"""
    source = """class A { void main(){ { int x; } """
    expected = "Error on line 1 col 34: <EOF>"
    assert Parser(source).parse() == expected


def test_055_error_duplicate_class_keyword():
    """Duplicate 'class' keyword"""
    source = """class class A { void main(){} }"""
    expected = "Error on line 1 col 6: class"
    assert Parser(source).parse() == expected


def test_056_error_missing_comma_in_param_call():
    """Missing comma between arguments in call"""
    source = """class A { void foo(int x; int y){} void main(){ this.foo(1 2); } }"""
    expected = "Error on line 1 col 59: 2"
    assert Parser(source).parse() == expected


def test_057_array_size_negative():
    """Array with negative size (syntactically valid, semantic error later)"""
    source = """class A { int[-1] a; }"""
    expected = "success"  # parser only checks syntax, semantic phase rejects negative size
    assert Parser(source).parse() == expected


def test_058_error_missing_comma_in_attribute_list():
    """Missing comma in attribute list"""
    source = """class A { int x y; }"""
    expected = "Error on line 1 col 16: y"
    assert Parser(source).parse() == expected


def test_059_error_wrong_method_header():
    """Method header malformed (missing identifier)"""
    source = """class A { void (int x) {} }"""
    expected = "Error on line 1 col 15: ("
    assert Parser(source).parse() == expected


def test_060_error_unclosed_comment_block():
    """Block comment not closed before EOF"""
    source = """class A { /* comment starts """
    expected = "Error on line 1 col 10: /"
    assert Parser(source).parse() == expected


def test_061_error_multiple_else_clauses():
    """Multiple else clauses in if"""
    source = """class A { void main(){ if x then y else z else t; } }"""
    expected = "Error on line 1 col 35: else"
    assert Parser(source).parse() == expected


def test_062_redeclare_variable_same_scope():
    """Redeclaration of local variable (parser accepts; semantic error)"""
    source = """class A { void main(){ int x; int x; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_063_error_invalid_number_format():
    """Invalid float exponent without digits"""
    source = """class A { void main(){ float f := 12e; } }"""
    expected = "Error on line 1 col 36: e"
    assert Parser(source).parse() == expected


def test_064_error_missing_colon_in_assignment():
    """Assignment missing := (using : instead)"""
    source = """class A { void main(){ int x = 2; } }"""
    expected = "Error Token ="
    assert Parser(source).parse() == expected


def test_065_return_in_constructor_allowed_syntax():
    """Return in constructor (parser accepts, semantic error)"""
    source = """class A { A(){ return 1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_066_error_wrong_param_separator():
    """Params separated by , instead of ;"""
    source = """class A { int foo(int x, float y) { return x; } }"""
    expected = "Error on line 1 col 25: float"
    assert Parser(source).parse() == expected


def test_067_error_unexpected_dot_usage():
    """Dot used incorrectly at start"""
    source = """.foo { }"""
    expected = "Error on line 1 col 0: ."
    assert Parser(source).parse() == expected


def test_068_error_incomplete_array_literal():
    """Array literal with trailing comma"""
    source = """class A { void main(){ int[3] a := {1,2, }; } }"""
    expected = "Error on line 1 col 41: }"
    assert Parser(source).parse() == expected


def test_069_error_string_with_newline():
    """String with illegal newline"""
    source = "class A { void main(){ string s := \"abc\nxyz\"; } }"
    expected = "Unclosed String: abc\n"
    assert Parser(source).parse() == expected


def test_070_reference_declaration_syntax():
    """Reference declaration with &"""
    source = """class A { void main(){ int & r := x; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


# ========================================
# C. Nested structures & complex expressions (071–100)
# ========================================
def test_071_nested_if_without_else():
    """If nested inside another if (no else on inner)"""
    source = """class A { void main(){ if a > 0 then if b > 0 then io.writeIntLn(1); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_072_nested_if_with_else_on_inner():
    """Nested if where inner has else"""
    source = """class A { void main(){ if a > 0 then if b > 0 then io.writeIntLn(1); else io.writeIntLn(2); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_073_if_else_ladder():
    """If-else ladder style chained"""
    source = """class A { void main(){ if x < 0 then io.writeIntLn(-1); else if x == 0 then io.writeIntLn(0); else io.writeIntLn(1); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_074_nested_if_with_braces():
    """Nested if with block statements in branches"""
    source = """class A { void main(){ if flag then { if c then { io.writeIntLn(1); } } else { io.writeIntLn(0); } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_075_if_with_complex_condition():
    """If with complex boolean condition using parentheses"""
    source = """class A { void main(){ if (a > b) && ((c < d) || (!e)) then io.writeIntLn(1); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_076_nested_for_loops_simple():
    """For loop inside for loop"""
    source = """class A { void main(){ for i := 1 to 3 do { for j := 0 to 2 do io.writeIntLn(i*j); } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_077_nested_for_with_break():
    """Inner loop contains break"""
    source = """class A { void main(){ for i := 1 to 3 do { for j := 0 to 2 do { if j == 1 then break; } } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_078_nested_for_with_continue():
    """Inner loop contains continue"""
    source = """class A { void main(){ for i := 1 to 3 do { for j := 0 to 2 do { if j == 1 then continue; } } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_079_for_with_if_inside():
    """For loop with an if inside the body"""
    source = """class A { void main(){ for i := 0 to 5 do { if i % 2 == 0 then io.writeIntLn(i); } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_080_for_with_nested_block_body():
    """For loop whose body is a nested block"""
    source = """class A { void main(){ for i := 0 to 2 do { { io.writeIntLn(i); } } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_081_deeply_nested_blocks():
    """Many nested blocks"""
    source = """class A { void main(){ { { { { { int x; } } } } } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_082_block_inside_if_and_for():
    """Block statements used inside if and for"""
    source = """class A { void main(){ if x then { for i := 1 to 2 do { io.writeIntLn(i); } } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_083_complex_member_access_and_index():
    """Complex member access with indexing and calls"""
    source = """class A { void main(){ a.b[2].c().d := 2; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_084_array_and_method_chaining():
    """Array element followed by method invocation and indexing"""
    source = """class A { void main(){ obj.arr[0].get().value := 10; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_085_method_chaining_simple():
    """Simple chaining of methods returning object references"""
    source = """class S { S & foo(){} S & bar(){} } class T { void main(){ S s; s.foo().bar(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_086_multi_level_chaining_fields_methods():
    """Multi-level chaining of fields and methods"""
    source = """class A { void main(){ this.x.y.z().a := 1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_087_complex_chaining_with_array_and_methods():
    """Complex chaining mixing arrays and methods"""
    source = """class A { void main(){ a.b[2].c().d[3].e(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_088_expression_with_all_operators():
    """Expression combining arithmetic, mod, integer division, unary"""
    source = """class A { void main(){ int x := -((a + b) * (c - d) \\ 2 % 3) + +e; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_089_string_and_number_mix_concat():
    """Concat string with arithmetic expression (syntax allowed)"""
    source = """class A { void main(){ string s := "a" ^ (1 + 2).toString(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_090_unary_and_logical_mix():
    """Unary minus and logical not combined"""
    source = """class A { void main(){ boolean b := !(!flag && (x < 0)); int y := -x; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_091_complex_return_expression():
    """Return a complex expression from a method"""
    source = """class A { int calc(){ return (1 + 2) * (3 - 4) + (5 \\ 2); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_092_two_classes_in_one_file():
    """Two class declarations in the same source file"""
    source = """class A {} class B { void main(){} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_093_inner_class_declaration():
    """Declaration of a nested class inside another class"""
    source = """class Outer { class Inner { int x; } void main(){} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_094_cross_class_attribute_access():
    """Cross-class attribute access through object variable"""
    source = """class A { int x; } class B { void main(){ A a; a.x := 1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_095_cross_class_method_call_chain():
    """Call a method on an object returned from another method"""
    source = """class A { A get(){ return this; } void main(){ this.get().get().get(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_096_multi_class_inheritance_chain():
    """Multiple classes with inheritance chain"""
    source = """class C {} class B extends C {} class A extends B { void main(){} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_097_array_index_expression_complex():
    """Complex index expressions inside assignment"""
    source = """class A { void main(){ a[b[2 + a.foo(1)] + 3] := c[d[1]]; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_098_constructor_and_method_mix():
    """Use constructors and methods in complex expressions"""
    source = """class R { R(){} int get(){ return 1; } } class T { void main(){ R r := new R(); io.writeIntLn((new R()).get()); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_099_ref_declaration_and_usage():
    """Reference variable declaration and usage"""
    source = """class A { void main(){ int x := 10; int & r := x; r := 20; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_100_complex_member_access_and_assignment():
    """Complex member access and assignment combining many features"""
    source = """
    class Node {
        Node left; Node right;
        void setVal(int v){ this.val := v; }
    }
    class Main {
        void main(){
            T t := (new C()).get();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def example1():
    """Complex member access and assignment combining many features"""
    source = """
    class Example1 {
        int factorial(int n){
            if n == 0 then return 1; else return n * this.factorial(n - 1);
        }

        void main(){
            int x;
            x := io.readInt();
            io.writeIntLn(this.factorial(x));
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
def example2():
    """Complex member access and assignment combining many features"""
    source = """
    class Shape {
        float length, width;
        float getArea() {}
        Shape(float length, width){
            this.length := length;
            this.width := width;
        }
    }

    class Rectangle extends Shape {
        float getArea(){
            return this.length * this.width;
        }
    }

    class Triangle extends Shape {
        float getArea(){
            return this.length * this.width / 2;
        }
    }

    class Example2 {
        void main(){
            Shape s;
            s := new Rectangle(3,4);
            io.writeFloatLn(s.getArea());
            s := new Triangle(3,4);
            io.writeFloatLn(s.getArea());
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
def example3():
    """Complex member access and assignment combining many features"""
    source = """
    class Rectangle {
        float length, width;
        static int count;

        # Default constructor
        Rectangle() {
            this.length := 1.0;
            this.width := 1.0;
            Rectangle.count := Rectangle.count + 1;
        }

        # Copy constructor
        Rectangle(Rectangle other) {
            this.length := other.length;
            this.width := other.width;
            Rectangle.count := Rectangle.count + 1;
        }

        # User-defined constructor
        Rectangle(float length; float width) {
            this.length := length;
            this.width := width;
            Rectangle.count := Rectangle.count + 1;
        }

        # Destructor
        ~Rectangle() {
            Rectangle.count := Rectangle.count - 1;
            io.writeStrLn("Rectangle destroyed");
        }

        float getArea() {
            return this.length * this.width;
        }

        static int getCount() {
            return Rectangle.count;
        }
    }

    class Example3 {
        void main() {
            # Using different constructors
            Rectangle r1 := new Rectangle();           # Default constructor
            Rectangle r2 := new Rectangle(5.0, 3.0);  # User-defined constructor
            Rectangle r3 := new Rectangle(r2);        # Copy constructor

            io.writeFloatLn(r1.getArea());  # 1.0
            io.writeFloatLn(r2.getArea());  # 15.0
            io.writeFloatLn(r3.getArea());  # 15.0
            io.writeIntLn(Rectangle.getCount());  # 3

            # Destructors will be called automatically when objects go out of scope
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
def test_qwe():
    """ Error: Non-boolean condition in if statement"""
    source = """
    class ConditionalError {
        void check() {
            int x := 5;
            string message := "hello";
            if x then {
                #io.writeStrLn("Invalid");
            }

            if message then {  # Error: TypeMismatchInStatement at if statement
                #io.writeStrLn("Also invalid");
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected