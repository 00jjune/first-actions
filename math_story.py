from math_utils import add
def math_story(name:str, x:int, y:int)->str:
    return f"{name}가 사과 {x}개를 가지고 있었는데 친구가  배{y}개를주어서 총  {add(x,y)}개의 과일을 가지고 있다."
