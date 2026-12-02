# practice.py —— 复现练习：凭记忆把 main.py 的接口重写一遍
# 用法：先自己想 2 分钟，卡住再翻 main.py 的对应段，看完关掉自己敲

from fastapi import FastAPI, HTTPException   # FastAPI=应用类；HTTPException=主动返回错误时用
from pydantic import BaseModel               # BaseModel=数据模型的父类，继承后自动校验+转JSON

app = FastAPI(title="练习")                   # 创建应用对象；title 会显示在 /docs 页面顶部


@app.get("/")                                # 装饰器：把下面这个函数注册成「GET /」的处理函数
def root():
    return{"ok": True}

@app.get("/hello/{name}")                    # {name} 是路径参数，花括号里的名字必须和函数参数名一致
def hello(name: str, times: int = 1):        # times 是查询参数（URL 里写 ?times=3）；有默认值所以可省略
    # TODO 2：把「你好，xxx！」重复 times 次，放进 {"greeting": ...}
    # 提示：字符串 * 数字 = 重复；用 f-string 拼名字
    return {"greeting": f"你好，{name}！" * times}


class StudentIn(BaseModel):                  # 请求体模型：描述「客户端发过来的 JSON 长什么样」
    name: str                                # 必填的字符串
    scores: list[int] = []                   # 可选的整数列表；不传就是空列表


@app.post("/students")                       # POST = 提交数据（这里用来「计算并返回」）
def create(stu: StudentIn):                  # 参数类型写成模型名，FastAPI 就会自动解析请求体
    if not stu.scores:
        raise HTTPException(status_code=400, detail="scores 不能为空")# TODO 3：scores 为空 → raise HTTPException(status_code=400, detail="scores 不能为空")
    avg =round(sum(stu.scores)/len(stu.scores),1)
    # elif =「前面的条件都不满足，才判断这一个」
    # 命中一个之后整条链就跳过，level 不会被后面的分支覆盖
    if avg >= 90:
        level = "优秀"
    elif avg >= 80:
        level = "良好"
    elif avg >= 70:
        level = "中等"
    elif avg >= 60:
        level = "及格"
    else:
        level = "不及格"

    # 三个字段一起返回；键名和验收表一致
    return {"name": stu.name, "average": avg, "level": level}