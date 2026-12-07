"""
FastAPI 第一个可运行 demo —— 看懂 → 遮住复现 → 提交

运行（只需要一次安装）：
    uv add fastapi "uvicorn[standard]"
启动（每次开发都要跑）：
    uv run uvicorn lesson2.main:app --reload
然后浏览器打开：
    http://127.0.0.1:8000/docs

为什么文件开头要写这段说明：
    一个星期后再打开这个文件，你会忘记「怎么跑它」。
    把这四条命令写在最上面，就不用去翻聊天记录了。
"""

# ---------------------------------------------------------------------------
# 导入区：用到的工具从哪里拿
# ---------------------------------------------------------------------------
# from 包 import 名字 ——「从哪个抽屉，拿哪个工具」
# FastAPI：应用类。app = FastAPI() 就是造一个服务对象。
# HTTPException：主动返回错误时抛它（例如数据不合法 → 400）。
# BaseModel：Pydantic 的模型父类。继承它，就自动获得「按类型校验 + 转 JSON」的能力。
# Field：给字段加约束（长度、默认值等）。不写 Field 也能用，但校验就只剩「类型」这一层。
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# 项目内的 Student 类：把「算平均 / 判等级 / 转 dict」收在一处。
# 注意它和上面两个不是一类东西：fastapi/pydantic 是第三方包，lesson2.student 是自己项目里的文件。
# 写成 lesson2.student 而不是 student，是因为从仓库根目录启动，lesson2 是一个包（目录下有 __init__.py）。
from lesson2.student import Student

# 创建应用对象。
# title / version 会显示在 /docs 页面顶部，纯装饰性，但面试演示时好看。
# 这个 app 变量名很关键：启动命令里的 `lesson2.main:app` 指的就是它。
app = FastAPI(title="我的第一个 API", version="0.1")


# ---------------------------------------------------------------------------
# 1. 最简单的接口：证明服务活着
# ---------------------------------------------------------------------------
# @app.get("/") 是「装饰器」：
#   它把下面这个普通函数「注册」成「收到 GET / 请求时该执行谁」。
#   不用装饰器的话，你得自己写 if 判断 URL 和请求方法（Flask 之前就是这么写的）。
# return 一个 dict，FastAPI 自动转成 JSON，并自动设置 Content-Type: application/json。
@app.get("/")
def read_root():
    return {"message": "服务已启动", "docs": "/docs"}


# ---------------------------------------------------------------------------
# 2. 路径参数 + 查询参数：URL 里的两种「变量」
# ---------------------------------------------------------------------------
# URL 里的 {name} 是「路径参数」：
#   函数参数名必须和花括号里的名字一致，否则 FastAPI 会当成两个不相关的东西。
#   访问 /hello/张三 时，name 自动是 "张三"。
# times 是「查询参数」：
#   它不在路径里，而在 ? 后面，例如 /hello/张三?times=3。
#   因为有默认值 =1，所以不传也不会报错 —— 这是查询参数和路径参数最大的区别。
# 类型注解 name: str、times: int 不只是给人看的：
#   FastAPI 靠它把 URL 里的字符串转成 int（?times=3 → times=3，整数），
#   传 ?times=abc 会自动返回 422，你一行校验代码都没写。
@app.get("/hello/{name}")
def say_hello(name: str, times: int = 1):
    # 字符串 * 整数 = 重复该字符串；times=3 时得到三遍「你好，xx！」连在一起。
    return {"greeting": f"你好，{name}！" * times}


# ---------------------------------------------------------------------------
# 3. 请求体模型：描述「客户端发过来的 JSON 长什么样」
# ---------------------------------------------------------------------------
# class StudentIn(BaseModel) 继承 BaseModel 后，这个类就变成「数据模板」：
#   - 字段类型写清楚，FastAPI 就知道请求体里必须有 name、scores
#   - 类型不对（比如 scores 传成字符串）→ 自动返回 422，并指出哪个字段错了
#   - 字段缺失（name 没传）→ 同样自动 422
# 注意类名以 In 结尾：表示「进来的数据」。返回给客户端的叫 StudentOut。
class StudentIn(BaseModel):
    # Field(min_length=1, max_length=20) 在「类型 str」之上再加一层约束：
    #   空字符串 "" 或超过 20 个字 → 自动 422。
    #   只写 name: str 的话，"" 是能通过的，这是常见漏洞。
    name: str = Field(min_length=1, max_length=20)

    # default_factory=list 而不是直接写 = []：
    #   直接写 = [] 会让所有实例共享同一个列表对象（Python 的经典坑），
    #   default_factory=list 表示「每次需要默认值时，现造一个新的空列表」。
    scores: list[int] = Field(default_factory=list)


# 这个是「出去的形状」：决定返回给客户端的 JSON 只包含哪几个字段。
# 有它就能挡住意外字段泄漏（比如以后 StudentIn 加了密码字段，也不会被返回）。
class StudentOut(BaseModel):
    name: str
    average: float
    level: str


# 把「算等级」单独抽成函数，而不是塞在接口里：
#   好处一：可以单独测试（不启动服务也能调用它）
#   好处二：save 接口也要用，抽出来就不用复制粘贴
# 注意判断顺序必须从高到低：先判 >=90，再 >=80……
#   如果先写 >=60，那 95 分会被判成「及格」（因为 95 也 >=60）。
def level_of(avg: float) -> str:
    if avg >= 90:
        return "优秀"   # 遇到第一个满足的条件就 return 了，后面的不会执行
    if avg >= 80:
        return "良好"
    if avg >= 70:
        return "中等"
    if avg >= 60:
        return "及格"
    return "不及格"      # 走到这里说明都不满足（<60），不需要再写条件


# ---------------------------------------------------------------------------
# 4. POST 接口：接收请求体、校验、计算、返回
# ---------------------------------------------------------------------------
# @app.post：POST 表示「提交数据」。GET 用于「查询」，POST 用于「创建/计算」。
# 参数 stu: StudentIn —— 类型写成模型名，FastAPI 就会去请求体里找 JSON，解析成对象。
# response_model=StudentOut 有两个作用：
#   1) 过滤输出：只返回 StudentOut 里声明的三个字段
#   2) 写进文档：/docs 页面会显示「响应长这样」，前端照着写就行
@app.post("/students", response_model=StudentOut)
def create_student(stu: StudentIn):
    # 空列表要单独判：sum([])/len([]) 会触发 ZeroDivisionError（除以 0），
    # 那会变成 500 服务器错误，而不是「你的输入有问题」的 400。
    # 400 = 客户端错；500 = 服务端错。这个区分在排查时很重要。
    if not stu.scores:
        raise HTTPException(status_code=400, detail="scores 不能为空")

    # 把「算平均 + 判等级」交给 Student 类去做（逻辑在 lesson2/student.py）。
    # 好处：这套算法只有一份，接口层只负责「收请求、校验、返回」，不再重复实现。
    student = Student(stu.name, stu.scores)

    # to_dict() 返回 {"name": ..., "average": ..., "level": ...} 三个字段。
    # response_model=StudentOut 会再校验一遍：字段对不上会直接报错，而不是悄悄少返回。
    return student.to_dict()


# ---------------------------------------------------------------------------
# 5. 内存存储：最小可用的「写进去 + 读出来」
# ---------------------------------------------------------------------------
# _db 是模块级变量（不在任何函数里），所以整个进程内共享。
# 开头下划线 _ 是约定：表示「内部用，别从外面 import 它」。
# 局限：数据只存在内存里，重启服务就清空。真实项目要换成数据库（W3 会做）。
_db: dict[str, StudentOut] = {}


@app.post("/students/save", response_model=StudentOut)
def save_student(stu: StudentIn):
    # 和 create_student 前半段一样：先校验、再算分。
    # 区别只在于「算完要存起来」，所以是两个接口而不是一个。
    if not stu.scores:
        raise HTTPException(status_code=400, detail="scores 不能为空")
    avg = round(sum(stu.scores) / len(stu.scores), 1)
    out = StudentOut(name=stu.name, average=avg, level=level_of(avg))

    # 用名字当 key：同名学生会覆盖（这就是最简单的「更新」语义）。
    _db[stu.name] = out
    return out


# 返回类型写 list[StudentOut]：/docs 会显示「返回一个数组」。
# list(_db.values()) —— values() 是视图对象，转成 list 才能被 JSON 序列化。
@app.get("/students", response_model=list[StudentOut])
def list_students():
    return list(_db.values())
