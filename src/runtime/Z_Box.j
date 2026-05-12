.source Z_Box.java
.class public Z_Box
.super java/lang/Object
.field content [LZ_Item;

.method public <init>()V
.var 0 is this LZ_Box; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	iconst_1
	anewarray Z_Item
	dup
	iconst_0
	new Z_Item
	dup
	invokespecial Z_Item/<init>()V
	aastore
	putfield Z_Box/content [LZ_Item;
	return
Label1:
.limit stack 7
.limit locals 1
.end method

.method public open()I
.var 0 is this LZ_Box; from Label0 to Label1
Label0:
	aload_0
	getfield Z_Box/content [LZ_Item;
	iconst_0
	aaload
	invokevirtual Z_Item/read()I
	ireturn
Label1:
.limit stack 2
.limit locals 1
.end method
