from pyclbr import Class

from fastapi import FastAPI,Path
#创建 FASTAPI 实例
app = FastAPI(title="RAG Knowledge Base")


@app.get("/health")
def health_check():
    return {"status": "ok"}

#async 异步函数，定义根路由
@app.get("/")
async def root():
    return {"message": "Hello World888"}

#访问 /hello 响应结果 msg: 你好 FastAPI
@app.get("/hello")
async def get_hello():
    return {"msg":"你好 FastAPI"}

#访问 /user/hello 响应结果：{"msg": "我正在学习 FastAPI...."}
@app.get("/user/hello")

async def get_user_hello():
    return {"msg": "我正在学习 FastAPI ...."}

#路径参数
@app.get("/book/{id}")

async def get_book(id: int):
    return {"id":id, "title": f"这是第{id}本书"}

#路径参数 用户
@app.get("/user/{id}")

async def get_user_id(id:int):
    return {"id": id,"name": f"这是  普通用户{id}"}


#路径参数 1-100之间的数字
@app.get("/path/{id}")

async def get_path_id(id:int = Path(...,gt=0,lt=101,description="id必须要在1-100之间")):
    return {"id": id,"msg": f"这是第{id}个路径"}

#
@app.get("/pathuser/{name}")

async def get_pathuser (name:str =Path(...,min_length=2,max_length=20,description="name长度必须在2-20之间")):
    return {"name": name,"msg": f"这是名为:{name}的作者"}

#接口1 以新闻分类id为参数设计URL,id范围为1-100
#接口2 以新闻分类名称为参数设计URL，分类名称长度为2-10
@app.get("/pathnews/{id}")

async def get_pathnews_id(id:int =Path(...,gt=0,lt=101,description="id必须在1-100之间")):
    return {"id":id,"msg": f"这是第{id}条新闻"}


@app.get("/pathnewsgoods/{goods}")

async def get_pathnewsgoods(goods:str =Path(...,min_length=2,max_length=10,description="名称长度应在2-10之间")):
    return {"goods":goods, "msg": f"这是新闻分类为{goods}的新闻"}

#查询参数  查询新闻->分页，skip:跳过多少条数据，limit:限制返回多少条数据
@app.get("/querynews")

async def get_querynews(skip:int=0,limit:int=10):
    return {"skip":skip,"limit":limit,"msg": f"这是查询新闻的分页数据，跳过{skip}条数据，限制返回{limit}条数据"}

from fastapi import Query

@app.get("/querynews2")

async def get_querynew2(skip:int =Query(0,description="跳过的记录数",lt=100),limit:int =Query(10,description="限制返回记录数")):
    return {"skip":skip,"limit":limit,"msg": f"这是查询新闻的分页数据，跳过{skip}条数据，限制返回{limit}条数据"}


#需求 设计接口查询图书 要求携带两个查询参数 图书分类和价格

#参数具体要求
#图书分类：默认值为python开发 长度限制5-255
#价格 限制大小范围为50-100
@app.get("/querybook")

async def get_querybook(goods:str =Query("python开发",min_length=5,max_length=255,description="名称长度是5-255之间"),price:int =Query(...,gt=49,lt=101)):
    return {"goods":goods,"price":price,"msg": f"这是查询书籍的分页数据，书籍名称为:{goods},价格为:{price}"}


#注册： 用户名和密码->str

from pydantic import BaseModel,Field
from fastapi import Body
class User(BaseModel):
    username:str =Field(default="张三",min_length=2,max_length=20,description="用户名长度必须在2-20之间")
    password:str =Field(...,min_length=6,max_length=20,description="密码长度必须在6-20之间")


@app.post("/register")

async def register(user:User):
    return user

#需求 请求体参数定义接口 新增图书 图书信息包含 书名 作者 出版社 售价
class User2(BaseModel):
    bookname:str
    author:str
    publish:str
    price:float


@app.post("/registerbook")

async def registerbook(user:User2):
    return user


class User3(BaseModel):
    bookname:str =Field(...,min_length=2,max_length=20,description="书名长度必须在2-20之间")
    author:str =Field(default="张三",min_length=2,max_length=10,description="作者长度必须在2-10之间")
    publish:str =Field(default="黑马出版社")
    price:float =Field(...,gt=0,description="价格必须大于0")

@app.post("/registerbook2")

async def registerbook2(user:User3):
    return user