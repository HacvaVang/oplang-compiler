.source Z_Worker.java
.class public Z_Worker
.super java/lang/Object
.field id I

.method public <init>()V
.var 0 is this LZ_Worker; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	iconst_0
	putfield Z_Worker/id I
	return
Label1:
.limit stack 2
.limit locals 1
.end method

.method public init(I)V
.var 0 is this LZ_Worker; from Label0 to Label1
.var 1 is id I from Label0 to Label1
Label0:
	aload_0
	iload_1
	putfield Z_Worker/id I
	return
Label1:
.limit stack 2
.limit locals 2
.end method
