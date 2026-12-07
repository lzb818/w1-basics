# student.py —— 一个学生类：数据（名字、分数）+ 方法（平均分、等级）
class Student:
    """一个学生：名字 + 分数，自己会算平均分和等级"""

    def __init__(self, name: str, scores: list[int]):
        self.name = name            # 把传进来的 name 存到"这个对象自己"身上
        self.scores = scores        # 分数也存到自己身上

    def average(self) -> float:
        """平均分：空列表返回 0.0，否则保留 1 位小数"""
        if not self.scores:         # 守卫：没分数就返回 0.0，避免 0/0 报错
            return 0.0
        return round(sum(self.scores) / len(self.scores), 1)

    def level(self) -> str:
        """等级：必须 elif，连续 if 会让后面的覆盖前面的"""
        avg = self.average()        # 先算一次，后面反复用
        if avg >= 90:
            return "优秀"
        elif avg >= 80:
            return "良好"
        elif avg >= 70:
            return "中等"
        elif avg >= 60:
            return "及格"
        else:
            return "不及格"

    def to_dict(self) -> dict:
        """转成字典：FastAPI 可以直接把它变成 JSON"""
        return {"name": self.name, "average": self.average(), "level": self.level()}
