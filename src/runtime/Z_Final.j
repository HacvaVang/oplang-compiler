.source Z_Final.java
.class public Z_Final
.super java/lang/Object
.field data [I

.method public <init>()V
.var 0 is this LZ_Final; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	iconst_1
	newarray int
	dup
	iconst_0
	bipush 100
	iastore
	putfield Z_Final/data [I
	return
Label1:
.limit stack 6
.limit locals 1
.end method

.method public read()I
.var 0 is this LZ_Final; from Label0 to Label1
Label0:
	aload_0
	getfield Z_Final/data [I
	iconst_0
	iaload
	ireturn
Label1:
.limit stack 2
.limit locals 1
.end method
