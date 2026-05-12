from utils import Tokenizer

# ============================================================
# A. Valid and invalid tokens (001–040)
# ============================================================

def test_001_identifier():
    source = "abc XYZ _temp var123"
    expected = "abc,XYZ,_temp,var123,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_002_keywords():
    source = "class static final void main"
    expected = "class,static,final,void,main,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_003_int_literal():
    source = "0 123 4567"
    expected = "0,123,4567,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_004_float_literal():
    source = "9.0 12e8 0.33E-3 128e+42"
    expected = "9.0,12e8,0.33E-3,128e+42,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_005_invalid_float_trailing_e():
    source = "2.12 143e"
    expected = "2.12,143,e,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_006_string_literal():
    source = "\"Hello\" \"He asked: \\\"Where?\\\"\""
    expected = "Hello,He asked: \\\"Where?\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_007_unclosed_string():
    source = "\"Hello"
    expected = "Unclosed String: Hello"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_008_illegal_escape():
    source = "\"Hi\\q\""
    expected = "Illegal Escape In String: Hi\\q"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_009_boolean_literal():
    source = "true false"
    expected = "true,false,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_010_operator_separator_all():
    source = "+ - * / \\ % == != < <= > >= && || ! ^ ; , . ( ) { } [ ] :"
    expected = "+,-,*,/,\\,%,==,!=,<,<=,>,>=,&&,||,!,^,;,,,.,(,),{,},[,],:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_011_identifier_with_digits():
    source = "abc123 var_1 _x9"
    expected = "abc123,var_1,_x9,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_012_invalid_identifier_start_digit():
    source = "1abc"
    expected = "1,abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_013_keyword_if_else():
    source = "if else then"
    expected = "if,else,then,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_014_keyword_for_downto():
    source = "for downto to"
    expected = "for,downto,to,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_015_integer_zero_and_large():
    source = "0 123456789"
    expected = "0,123456789,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_016_float_without_exponent():
    source = "3.14 0.001 10.0"
    expected = "3.14,0.001,10.0,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_017_float_with_exponent():
    source = "6.02e23 1e-9 7E+5"
    expected = "6.02e23,1e-9,7E+5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_018_float_simple():
    source = "0.5"
    expected = "0.5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_019_string_with_escape():
    source = "\"Line1\\nLine2\""
    expected = "Line1\\nLine2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_020_string_with_tab_and_quote():
    source = "\"Hello\\tWorld\\\"!\""
    expected = "Hello\\tWorld\\\"!,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_021_boolean_true():
    source = "true"
    expected = "true,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_022_boolean_false():
    source = "false"
    expected = "false,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_023_boolean_mixed_case_identifier():
    source = "True falsex"
    expected = "True,falsex,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_024_boolean_in_expression():
    source = "if true then return false;"
    expected = "if,true,then,return,false,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_025_boolean_assignment():
    source = "boolean flag := true;"
    expected = "boolean,flag,:=,true,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_026_operator_plus_minus():
    source = "+ -"
    expected = "+,-,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_027_operator_multiply_divide():
    source = "* / \\"
    expected = "*,/,\\,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_028_operator_modulus():
    source = "%"
    expected = "%,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_029_operator_equal_not_equal():
    source = "== !="
    expected = "==,!=,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_030_operator_relational():
    source = "< <= > >="
    expected = "<,<=,>,>=,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_031_operator_logical_and_or():
    source = "&& ||"
    expected = "&&,||,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_032_operator_logical_not():
    source = "!"
    expected = "!,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_033_operator_concat():
    source = "\"a\" ^ \"b\""
    expected = "a,^,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_034_operator_mixed_expression():
    source = "a + b * c - d / e"
    expected = "a,+,b,*,c,-,d,/,e,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_035_operator_with_assignment():
    source = "x := x + 1;"
    expected = "x,:=,x,+,1,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_036_operator_chained_relations():
    source = "a < b && b <= c || c == d"
    expected = "a,<,b,&&,b,<=,c,||,c,==,d,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_037_operator_nested_not():
    source = "!(a == b)"
    expected = "!,(,a,==,b,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_038_operator_integer_div_mod():
    source = "10 \\ 3 % 2"
    expected = "10,\\,3,%,2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_039_operator_unary_plus_minus():
    source = "-5 + +3"
    expected = "-,5,+,+,3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_040_operator_combined():
    source = "(a+b)*(c-d)"
    expected = "(,a,+,b,),*,(,c,-,d,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

# ============================================================
# B. Error handling (041–080)
# ============================================================

def test_041_separator_semicolon_colon():
    source = ": ;"
    expected = ":,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_042_separator_comma_dot():
    source = ", ."
    expected = ",,.,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_043_separator_parentheses():
    source = "()"
    expected = "(,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_044_separator_braces():
    source = "{}"
    expected = "{,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_045_separator_square_brackets():
    source = "[]"
    expected = "[,],EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_046_separator_mixed():
    source = "(a[2]);"
    expected = "(,a,[,2,],),;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_047_separator_nested():
    source = "{ ( [ ] ) }"
    expected = "{,(,[,],),},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_048_separator_class_member():
    source = "class A { int x; }"
    expected = "class,A,{,int,x,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_049_separator_method_decl():
    source = "void f() {}"
    expected = "void,f,(,),{,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_050_separator_array_decl():
    source = "int[5] arr;"
    expected = "int,[,5,],arr,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_051_special_tilde_destructor():
    source = "~Rectangle() {}"
    expected = "~,Rectangle,(,),{,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_052_special_ampersand_reference():
    source = "int & ref := x;"
    expected = "int,&,ref,:=,x,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_053_line_comment_simple():
    source = "# this is a comment\nx := 1;"
    expected = "x,:=,1,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_054_block_comment_simple():
    source = "/* comment */ y := 2;"
    expected = "y,:=,2,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_055_block_comment_multiline():
    source = "/* line1\n line2 */ z := 3;"
    expected = "z,:=,3,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_056_comment_with_symbols():
    source = "# ignore + - * /\na := 4;"
    expected = "a,:=,4,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_057_comment_hash_in_block():
    source = "/* # still comment */ b := 5;"
    expected = "b,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_058_block_comment_unclosed():
    source = "/* unclosed "
    expected = "/,*,unclosed,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_059_line_comment_end_file():
    source = "x := 10; # end"
    expected = "x,:=,10,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_060_comment_between_tokens():
    source = "a /* comment */ + b"
    expected = "a,+,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_061_identifier_with_underscore_only():
    source = "_"
    expected = "_,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_062_identifier_mixed_case():
    source = "VarName varNAME"
    expected = "VarName,varNAME,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_063_identifier_with_long_name():
    source = "this_is_a_very_long_identifier123"
    expected = "this_is_a_very_long_identifier123,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_064_integer_with_leading_zeros():
    source = "000123"
    expected = "000123,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_065_large_integer_literal():
    source = "999999999999999"
    expected = "999999999999999,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_066_float_with_dot_only():
    source = "1."
    expected = "1.,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_067_float_exponent_lowercase():
    source = "2e10"
    expected = "2e10,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_068_float_exponent_uppercase():
    source = "3E5"
    expected = "3E5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_069_float_with_sign_in_exponent():
    source = "4.5e-2"
    expected = "4.5e-2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_070_multiple_numbers():
    source = "1 2.0 3e4"
    expected = "1,2.0,3e4,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_071_empty_string():
    source = "\"\""
    expected = ",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_072_string_with_newline_escape():
    source = "\"Line1\\nLine2\""
    expected = "Line1\\nLine2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_073_string_with_tab_and_backslash():
    source = "\"Hello\\t\\\\World\""
    expected = "Hello\\t\\\\World,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_074_unclosed_string_multiline():
    source = "\"Hello\nWorld"
    expected = "Unclosed String: Hello\n"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_075_illegal_escape_in_string():
    source = "\"Hi\\a\""
    expected = "Illegal Escape In String: Hi\\a"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_076_double_colon_operator():
    source = "x::y"
    expected = "x,:,:,y,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_077_arrow_operator():
    source = "a -> b"
    expected = "a,-,>,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_078_chained_operators():
    source = "+++---"
    expected = "+,+,+,-,-,-,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_079_colon_and_assign():
    source = ": :="
    expected = ":,:=,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_080_tilde_and_identifier():
    source = "~MyClass"
    expected = "~,MyClass,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

# ============================================================
# C. Edge cases & boundary conditions (081–100)
# ============================================================

def test_081_reference_type():
    source = "int& ref"
    expected = "int,&,ref,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_082_error_token_at():
    source = "@"
    expected = "Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_083_block_comment_before_eof():
    source = "/* comment */"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_084_unclosed_block_comment_at_eof():
    source = "/* not closed"
    expected = "/,*,not,closed,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_085_block_comment_inside_code():
    source = "a/*ignored*/b"
    expected = "a,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_086_line_comment_with_symbols():
    source = "# + - * /\nx"
    expected = "x,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_087_line_comment_only():
    source = "# just a comment"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_088_keyword_class_decl():
    source = "class A {}"
    expected = "class,A,{,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_089_keyword_method_decl():
    source = "void f() {}"
    expected = "void,f,(,),{,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_090_object_creation():
    source = "new Rectangle(3,4)"
    expected = "new,Rectangle,(,3,,,4,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_091_array_literal():
    source = "{1,2,3}"
    expected = "{,1,,,2,,,3,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_092_method_call():
    source = "io.writeIntLn(5);"
    expected = "io,.,writeIntLn,(,5,),;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_093_nested_parentheses():
    source = "((a+b))"
    expected = "(,(,a,+,b,),),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_094_array_access():
    source = "arr[10]"
    expected = "arr,[,10,],EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_095_multiple_statements():
    source = "x:=1; y:=2;"
    expected = "x,:=,1,;,y,:=,2,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_096_if_else_statement():
    source = "if x then y else z"
    expected = "if,x,then,y,else,z,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_097_for_loop():
    source = "for i := 1 to 10 do x := x+1;"
    expected = "for,i,:=,1,to,10,do,x,:=,x,+,1,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_098_boolean_expression():
    source = "true && false || !x"
    expected = "true,&&,false,||,!,x,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_099_relational_expression():
    source = "a <= b != c > d"
    expected = "a,<=,b,!=,c,>,d,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_100_mixed_code_snippet():
    source = """class MathUtils {
                    static void swap(int & a; int & b) {
                        int temp := a;
                        a := b;
                        b := temp;
                    }

                    static void modifyArray(int[5] & arr; int index; int value) {
                        arr[index] := value;
                    }

                    static int & findMax(int[5] & arr) {
                        int & max := arr[0];
                        for i := 1 to 4 do {
                            if (arr[i] > max) then {
                                max := arr[i];
                            }
                        }
                        return max;
                    }
                }

                class StringBuilder {
                    string & content;

                    StringBuilder(string & content) {
                        this.content := content;
                    }

                    StringBuilder & append(string & text) {
                        this.content := this.content ^ text;
                        return this;
                    }

                    StringBuilder & appendLine(string & text) {
                        this.content := this.content ^ text ^ "\n";
                        return this;
                    }

                    string & toString() {
                        return this.content;
                    }
                }

                class Example4 {
                    void main() {
                        # Reference variables
                        int x := 10, y := 20;
                        int & xRef := x;
                        int & yRef := y;

                        io.writeIntLn(xRef);  # 10
                        io.writeIntLn(yRef);  # 20

                        # Pass by reference
                        MathUtils.swap(x, y);
                        io.writeIntLn(x);  # 20
                        io.writeIntLn(y);  # 10

                        # Array references
                        int[5] numbers := {1, 2, 3, 4, 5};
                        MathUtils.modifyArray(numbers, 2, 99);
                        io.writeIntLn(numbers[2]);  # 99

                        # Reference return
                        int & maxRef := MathUtils.findMax(numbers);
                        maxRef := 100;
                        io.writeIntLn(numbers[2]);  # 100

                        # Method chaining with references
                        string text := "Hello";
                        StringBuilder & builder := new StringBuilder(text);
                        builder.append(" ").append("World").appendLine("!");
                        io.writeStrLn(builder.toString());  # "Hello World!\n"
                    }
                }"""
    expected = "class,Test,{,int,x,;,void,main,(,),{,x,:=,10,;,},},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
