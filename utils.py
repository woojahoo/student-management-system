import functools
import logging


logger = logging.getLogger(__name__)

def log_call(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        logger.info(f'[日志]开始执行函数：{func.__name__}')

        try:
            result = func(*args,**kwargs)
        except Exception:
            logger.exception(f'[日志]函数{func.__name__}执行失败')
            raise

        logger.info(f"{func.__name__}执行完成")
        return result
    
    return wrapper