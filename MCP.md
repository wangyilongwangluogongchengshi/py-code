- `2024年`Anthropic提出的

> 这个东西是个什么东西？
>
> `协议`，agent和和个个工具之间的通信。就像是客户端与服务器的通信协议`http` `https`
>
> 为什么要出现这个东西，这个东西解决了什么问题
> 因为Agent想要做完一件事情，也许会进行多个工具（`mcp-server`）的使用
>
> 那Agent想完完成一件事情  需要学习好多种"语言"，如果每一个工具都暴露符合MCP协议连接的方式，那么agent就可以都按照这个规范去连接`mcp-server`
>
> 可以把他想象成一个集成了多个接口的转接头
> 
>
> 
>
> ![image-20250616233112858](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250616233112858.png)
>
> 

- MCP的通信协议有两种类型 `STDIO`和`SSE`

> **SSE**：远程通信
>
> ```json
> {
>   "mcpServers": {
>     "browser-use-mcp-server": {
>       "url": "http://localhost:8000/sse"
>     }
>   }
> }
> ```
>
> **STDIO**：本地命令行通信
>
> 
>
> ```json
> {
>   "mcpServers": {
>     "mongodb": {
>       "command": "npx",
>       "args": [
>         "-y",
>         "@modelcontextprotocol/server-filesystem",
>         "~/Downloads"
>       ]
>     }
>   }
> }
> 
> ```
>
> windows的方式
>
> ```json
> {
>   "mcpServers": {
>     "mongodb": {
>       "command": "cmd",
>       "args": [
>         "/c",
>         "npx",
>         "-y",
>         "@modelcontextprotocol/server-filesystem",
>         "~/Downloads"
>       ]
>     }
>   }
> }
> 
> ```

- 来看个小例子

```python
from fastmcp import FastMCP
import requests
keyList = [
    {
        "key":"6809637769959178254",
        "name":"后端"
    },
     {
        "key":"6809637767543259144",
        "name":"前端"
    },
       {
        "key":"6809637773935378440",
        "name":"人工智能"
    }
]

mcp = FastMCP("My MCP Server")

@mcp.tool('getAllUserList',description='获取周榜热度排行的前十名的作者')

def getAllUserList(type:str = '后端'):
    postKey = ''
    for item in keyList:
        if item['name'] == type:
            postKey = item['key']
            break
        
    if not postKey:
        return "未找到对应的类型"
    
    resData = requests.post('https://api.juejin.cn/user_api/v1/quality_user/rank?aid=2608&uuid=7462262363895858751&spider=0',{
    "item_rank_type": 1,
    "item_sub_rank_type": postKey,
    }).json()
    
    userRankList = resData['data']['user_rank_list']
    print(userRankList)
    return userRankList

print("__name__:", __name__)
if __name__ == "__main__":
    mcp.run(transport='stdio')
    
```

- 然后通过Cline进行配置  
  ```json
  {
    "mcpServers": {
      "github.com/executeautomation/mcp-playwright": {
        "autoApprove": [],
        "disabled": true,
        "timeout": 60,
        "type": "stdio",
        "command": "npx",
        "args": [
          "-y",
          "@executeautomation/playwright-mcp-server"
        ]
      },
      "testMCPServer": {
        "autoApprove": [],
        "disabled": false,
        "timeout": 60,
        "type": "stdio",
        "command": "uv",
        "args": [
          "--directory",
          "/Users/wangkehui/Desktop/project/MCP/1",
          "run",
          "main.py"
        ]
      }
    }
  }
  ```

  ![image-20250617212252873](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250617212252873.png)

![image-20250617212311975](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250617212311975.png)

![image-20250617212418216](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250617212418216.png)

从上边这张图可以看出来  当这个MCPServer 安装好之后，Cline就已经获取到了这个MCP的调用以及这个工具是怎么使用的



这个其实就归根于Cline安装MCPServer的时候，会和MCPserver建立链接。这个建立连接的过程底层是fastMCP帮我们做的。
他在里面做了什么可以简单做一下了解，过程类似于**三次握手**

- 首先 Cline会向MCP发送建立链接请求  会带着MCPClient的一些信息发送给MCPServer

```json
{
  "method":"initialize",
  "jsonrpc":"2.0",
  id:"0",
  "params":{
    "clientInfo":{
      "name":"test",
      "version":"1.0.0"
    }
  }
}
```

- MCPServer收到之后会想Cline回复

```json
{
   "jsonrpc":"2.0",
   "result":{
     //这里回复的东西大概就是介绍一下自己，告诉它  我们可以建立连接
   }
}
```

- Cline 然后会想MCPServer发送两个请求
  - 第一个是`{"jsonrpc":"2.0",method:"notifications/initialized"}`意思大概就是好的  开始初始化一些东西吧
  - 紧接着Cline会发送第二个请求`{"jsonrpc":"2.0",method:"tools/list"}`很明显这个过程就是找MCPServer要他的工具列表
- MCPServer收到`tools/list`的请求后会把工具列表返回给Cline，格式大概是这个样子的

```json
{
  "jsonrpc":2.0,
  "result":[
    {"name":"getAllUserList","desc":"获取周榜热度排行的前十名的作者","inputSchema":{
      "properties":{
        "type":{
          "title":"type",
          "type":"string"
        }
      }
    }}
    // 等等 的tool发送给Cline去让它知道有哪写工具
  ]
}
```

再之后呢 就是Cline向MCPServer获取一些资源文件之类的东西，这就不细说了  核心在前边几次交互就已经完成了
这个资源是什么呢 比如我们都知道 PlayWright  他这个东西可能会带这个一个内置的chrome，它就可以看做是一个资源文件。



> Cline和MCP之间建立连接以及初始化的过程就已经结束了
>
> 下面就是Cline在合适的时机去掉用MCPServer了
>
> **我们下边来看一下调用的时候都发生了一些什么**

- 首先Cline自己会通过之前获取的工具列表去获取合适的工具，然后进行调用

```json
{
  "jsonrpc":2.0,
  "method":"tools/call",
  "params":{
    "name":"getAllUserList",
    "arguments":{
      "type":"前端"
    }
  }
}
```

- 然后 工具会讲返回结果返回给他 后边就是大模型去整理获取到的信息啦

# McpHost 和模型之间的沟通

> 前边我们说明了mcpserver和MCPHOST之间的沟通
>
> ![image-20250704214905220](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704214905220.png)

- 首先Cline与模型建立连接后会给我系统提示词 发给到模型

  这里面包括了  介绍 和模型定义身份  怎么调用工具  我的工具有哪些这类的东西  列举已经关联的MCP工具  并介绍每个MCP中的tool 供给模型分析

  ![image-20250704220432550](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704220432550.png)

  ![image-20250704220618928](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704220618928.png)

  ![image-20250704220658753](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704220658753.png)

  - ![image-20250704220748261](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704220748261.png)

  ![image-20250704220839276](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704220839276.png)

  ![image-20250704221409674](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704221409674.png)

  ![image-20250704221620877](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704221620877.png)

  

  > 思考行动观察对应了
  > tought   action  observation
  >
  > ReAct
  >
  > 这个东西的理念提出  就是在阐述  让模型自主思考 不需要人为干预的情况下 自助调用外部工具

  ![image-20250704222015570](/Users/wangkehui/Library/Application Support/typora-user-images/image-20250704222015570.png)

