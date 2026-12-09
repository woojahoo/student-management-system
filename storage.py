# 要求：
# 1. save_students() 将学生列表保存到 JSON 文件。
# 2. load_students() 从 JSON 文件恢复学生列表。
# 3. 如果文件不存在，返回空列表。
# 4. 如果 JSON 格式错误，不允许默默返回空列表，需要明确报告异常。
# 5. 正确处理中文。

import json
import logging 
from typing import List,Dict
from exceptions import StudentDataError

logger = logging.getLogger(__name__)

def save_students(students:List[Dict], file_path:str) -> None:
    # 1. save_students() 将学生列表保存到 JSON 文件。
    logger.info("保存%d条学生数据到%s",len(students),file_path)
    with open(file_path,"w",encoding="utf-8") as f:
        json.dump(students,f,ensure_ascii=False,indent=2)
    logger.info("保存完成至%s",file_path)


def load_students(file_path:str) -> List[Dict]:
    # 2. load_students() 从 JSON 文件恢复学生列表。
    try:
        with open(file_path,"r",encoding="utf-8") as f:
            data =  json.load(f)
    except FileNotFoundError:   # 3. 如果文件不存在，返回空列表。
        logger.info("文件%s不存在，返回空列表",file_path)
        return []
    except json.JSONDecodeError as e:
        logger.exception("JSON格式错误：%s",file_path)
        raise StudentDataError(f"文件{file_path}的JSON格式错误") from e
    
    #不是列表，也算数据非法
    if not isinstance(data,list) or not all(   
        isinstance(s,dict) and {"name","age","score"} <= s.keys() for s in data
    ):
        logger.error("学生数据结构不合法：%s",file_path)
        raise StudentDataError(f"文件{file_path}的数据不合法")

    logger.info("读取完成，共%d条",len(data))
    return data
    
    
