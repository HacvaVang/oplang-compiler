.source Z_Derived.java
.class public Z_Derived
.super Z_Base

.method public <init>()V
.var 0 is this LZ_Derived; from Label0 to Label1
Label0:
	aload_0
	invokespecial Z_Base/<init>()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method

.method public hook()V
.var 0 is this LZ_Derived; from Label0 to Label1
Label0:
	bipush 99
	invokestatic io/writeInt(I)V
	return
Label1:
.limit stack 1
.limit locals 1
.end method
