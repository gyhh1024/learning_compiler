# Lab 2: Expression Parser (表达式解析)

## 学习目标

- 理解 Pratt 解析器（自顶向下算符优先）的核心思想
- 掌握运算符优先级和结合性的处理
- 理解 "前缀解析" vs "中缀解析"
- 掌握递归下降中如何避免左递归

## 背景知识

### 为什么不用纯递归下降解析表达式？

纯递归下降对表达式解析会非常繁琐。比如处理 `a + b * c - d` 时需要：
- 为每个优先级单独写一个方法
- 每个方法都要处理左递归问题

**Pratt 解析器**只用两个核心函数就解决了所有优先级问题：
1. `_parse_primary()` — 解析"原子"表达式（字面量、变量、括号、一元运算符）
2. `_parse_precedence(precedence)` — 核心循环，决定是否继续解析运算符

### Pratt 解析器的核心循环

```python
def _parse_precedence(self, precedence):
    left = self._parse_primary()          # 1. 解析前缀
    while True:
        op = self._peek()
        op_prec = self._get_precedence(op)
        if op_prec < precedence:          # 2. 优先级不够就停下
            break
        self._advance()                    # 3. 吃掉运算符
        right = self._parse_precedence(    # 4. 解析右操作数
            op_prec + 1                    #    (左结合: +1)
        )
        left = BinaryExpr(left, op, right) # 5. 构建节点
    return left
```

### 优先级表

| 运算符 | 优先级 | 结合性 |
|--------|--------|--------|
| `\|\|` | 2 | 左 |
| `&&` | 3 | 左 |
| `==` `!=` | 4 | 左 |
| `<` `>` `<=` `>=` | 5 | 左 |
| `+` `-` | 6 | 左 |
| `*` `/` `%` | 7 | 左 |
| `-` `!` (前缀) | 8 | — |

## 你需要完成的部分

打开 `src/parser.py`，完成 Lab 2 标记的四个方法：

### 1. `_get_precedence(token)` — 返回运算符的优先级

这是最简单的。根据 token 类型查表返回优先级数字。返回 `PREC_NONE` 如果不是二元运算符。

### 2. `_parse_primary()` — 解析原子表达式

根据当前 token 类型分派：
- `INTEGER` → `IntegerLiteral`
- `TRUE`/`FALSE` → `BoolLiteral`
- `IDENT` → `VarRef`（或 `FuncCall`，如果后面跟 `(`）
- `(` → 递归解析括号内表达式
- `-` (前缀) → `UnaryExpr`
- `!` → `UnaryExpr`

### 3. `_parse_precedence(precedence)` — 核心循环

先调用 `_parse_primary()` 得到 `left`，然后循环：只要下一个 token 的优先级 >= `precedence`，就把它解析为中缀运算符。

### 4. `parse_expression()` — 入口

调用 `_parse_precedence(PREC_ASSIGN)`。

## 提示

- 对于中缀运算符，注意左右结合：左结合传 `op_prec + 1`，右结合传 `op_prec`
- 函数调用也在 `_parse_primary()` 中处理：当看到 `IDENT` 后面跟 `(`，解析参数列表
- 一元 `-` 可以多次嵌套（如 `--x`），通过递归 `_parse_precedence(PREC_UNARY)` 实现

## 验证

```bash
cd tiny-compiler
python -m pytest tests/test_parser.py -v -k "TestPrimary or TestArithmetic or TestComparison or TestLogical or TestUnary or TestFunctionCalls"
```

## 思考题

1. 如果想让 `^` (幂运算) 成为右结合的，应该如何修改 `_parse_precedence`？
2. 解析表达式 `a + b * c` 时，`_parse_precedence` 被调用了多少次？
3. Pratt 解析器相比纯 BNF + 递归下降有什么优势？
