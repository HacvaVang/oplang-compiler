.source Z_Utils.java
.class public Z_Utils
.super java/lang/Object

.method public <init>()V
.var 0 is this LZ_Utils; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method

.method public static create()LZ_SuperBase;
Label0:
	new Z_SubClass
	dup
	invokespecial Z_SubClass/<init>()V
	areturn
Label1:
.limit stack 2
.limit locals 0
.end method
