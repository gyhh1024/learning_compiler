# Lab 3: Statement Parser (语句解析)

## 学习目标

- 掌握递归下降解析的核心模式：根据首个 token 分派
- 理解语句 (Statement) 和表达式 (Expression) 的区别
- 掌握代码块的嵌套解析
- 理解 if/while 等控制流语句的 AST 结构

## 背景知识

### 语句 vs 表达式

| | 表达式 (Expression) | 语句 (Statement) |
|---|---|---|
| 有值吗？ | 有（返回一个值） | 无（执行一个动作） |
| 可以嵌套在表达式中吗？ | 可以 | 不可以 |
| 例子 | `a + b`, `foo()`, `x * 2` | `if`, `while`, `return`, `x = 5` |
| 以分号结尾吗？ | 不一定 | 大多数需要 |

### 递归下降的语句解析

语句解析非常直接——看第一个 token，决定是什么语句，然后调用对应的解析方法：

```
当前token是 "if"    → _parse_if()
当前token是 "while" → _parse_while()
当前token是 "{"     → _parse_block()
当前token是 "return"→ _parse_return()
当前token是 "print" → _parse_print()
当前token是标识符   → 看后面是 ':' (变量声明) 还是 '=' (赋值) 还是 '(' (表达式语句)
```

每种语句的解析方法都是独立的，这就是**递归下降**的"下降"部分——从高层的 `parse_statement` 下降到各种具体的解析方法。

## 你需要完成的部分

打开 `src/parser.py`，完成 Lab 3 标记的七个方法：

### 1. `parse_statement()` — 语句分派

根据第一个 token 判断语句类型，调用对应方法。这是递归下降解析器的核心分派逻辑。

### 2. `_parse_block()` — 解析代码块

```
{ statement* }
```

循环解析语句直到遇到 `}`。

### 3. `_parse_var_decl()` — 解析变量声明

```
IDENT : type = expr ;
```

### 4. `_parse_if()` — 解析 if 语句

```
if ( expr ) block
if ( expr ) block else block
```

### 5. `_parse_while()` — 解析 while 循环

```
while ( expr ) block
```

### 6. `_parse_return()` — 解析 return 语句

```
return ;
return expr ;
```

### 7. `_parse_print()` — 解析 print 语句

```
print expr ;
```

## 提示

- 对于需要区分变量声明和赋值的场景：先保存 IDENT token，peek 下一个 token。
  如果是 `:` → 变量声明；如果是 `=` → 赋值；否则可能是表达式语句。
- 注意：赋值语句也可能以标识符开头（`x = 5;`），但变量声明有 `:` 类型注解。
- `_parse_block()` 内部不要创建新作用域——作用域是语义分析阶段（Lab 5）的事。
- 每个解析方法都要消费掉属于它的所有 token（包括结尾的 `;` 或 `}`）。

## 验证

```bash
cd tiny-compiler
python -m pytest tests/test_parser.py -v -k "TestStatements"
```

你应该看到 12 个测试全部通过。

## 思考题

1. 为什么 `_parse_block()` 不需要检查 EOF（只检查 `}`）？
2. 如果允许在代码块中嵌套代码块（`{ { x = 1; } }`），现有代码需要改吗？
3. `if` 语句的 `else` 部分是可选的——如何在 AST 中表示这一点？
