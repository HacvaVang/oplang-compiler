.source Z_Base.java
.class public Z_Base
.super java/lang/Object

.method public <init>()V
.var 0 is this LZ_Base; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method

.method public hook()V
.var 0 is this LZ_Base; from Label0 to Label1
Label0:
	return
Label1:
.limit stack 0
.limit locals 1
.end method

.method public run()V
.var 0 is this LZ_Base; from Label0 to Label1
Label0:
	aload_0
	invokevirtual Z_Base/hook()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method
