.source Test.java
.class public Test
.super java/lang/Object
.field data [I

.method public <init>()V
.var 0 is this LTest; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	iconst_1
	newarray int
	dup
	iconst_0
	iconst_0
	iastore
	putfield Test/data [I
	return
Label1:
.limit stack 6
.limit locals 1
.end method
