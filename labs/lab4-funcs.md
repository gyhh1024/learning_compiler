# Lab 4: Function & Program Parser (函数与顶层解析)

## 学习目标

- 理解编译器如何解析完整程序
- 掌握函数声明（参数列表、返回类型）的解析
- 理解 "顶层" (top-level) 和 "内部" 解析的区别
- 完成解析器的最后拼图

## 背景知识

### 编译器的顶层结构

一个 MiniLang 程序就是一系列函数声明：

```
Program → FuncDecl*
FuncDecl → fn IDENT ( params ) -> type block
```

和 C 语言类似，MiniLang 没有类或模块——所有东西都在函数里。`main()` 是程序的入口。

### 函数声明的组成部分

```
fn add(a: int, b: int) -> int {
    return a + b;
}
│  │   │  │    │  │      │  │     │
│  │   │  │    │  │      │  │     └── 函数体 (block)
│  │   │  │    │  │      │  └── 返回类型
│  │   │  │    │  │      └── ->
│  │   │  │    │  └── 参数类型
│  │   │  │    └── :
│  │   │  └── 参数名
│  │   └── ,
│  └── 参数名
└── fn 关键字
```

## 你需要完成的部分

打开 `src/parser.py`，完成 Lab 4 标记的三个方法：

### 1. `parse_program()` — 解析整个程序

循环调用 `_parse_func_decl()` 直到遇到 EOF。将所有函数声明收集到 `Program.funcs` 列表中。

### 2. `_parse_func_decl()` — 解析一个函数声明

按顺序解析：
1. `fn` 关键字
2. 函数名 (IDENT)
3. `(`
4. 参数列表 (`_parse_params()`)
5. `)`
6. 可选的 `-> type`（如果下一个 token 是 ARROW）
7. 函数体 (`_parse_block()`)

### 3. `_parse_params()` — 解析参数列表

解析 `IDENT : type (, IDENT : type)*` 模式。注意第一个参数之前没有逗号，后续参数之前有逗号。

## 提示

- 返回类型是可选的：如果函数头后面没有 `->`，默认返回类型为 `"int"`
- 参数列表可以为空：`fn main() { }`
- `parse_program()` 不需要消费 EOF token——它就是循环的终止条件
- 参数名和类型之间用 `:` 分隔

## 验证

```bash
cd tiny-compiler
python -m pytest tests/test_parser_full.py -v
```

你应该看到 9 个测试全部通过。

## 思考题

1. 解析器现在能处理什么情况下的语法错误？想想如果用户漏掉了 `}` 会发生什么？
2. 如果 MiniLang 以后要支持全局变量声明（函数外的 `x: int = 5;`），需要修改哪些地方？
3. 为什么函数声明要区分"参数"和"局部变量"——它们都在同一个作用域中吗？
