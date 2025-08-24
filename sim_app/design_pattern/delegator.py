"""
委托器模式
"""

import functools


def delegate_to(delegate_type: type, attribute_name: str):
    """
    类装饰器，将未定义的方法调用委托给指定属性

    Args:
        delegate_type: 被代理对象的类型
        attribute_name: 被代理对象的属性名
    """

    def decorator(cls):
        # 保存原始 __init__ 方法
        original_init = getattr(cls, "__init__", None)

        def new_init(self, *args, **kwargs):
            # 调用原始 __init__
            if original_init:
                original_init(self, *args, **kwargs)

            # 获取被代理对象
            delegate = getattr(self, attribute_name, None)

            # 类型检查（如果指定了类型）
            if not isinstance(delegate, delegate_type):
                raise TypeError(
                    f"""Attribute '{attribute_name}' must be of type {delegate_type.__name__},
                    but got {type(delegate).__name__}"""
                )

        # 重写 __getattr__ 方法
        def __getattr__(self, name):
            delegate = getattr(self, attribute_name)
            if hasattr(delegate, name):
                attr = getattr(delegate, name)
                if callable(attr):
                    # 返回一个包装函数，保留方法签名
                    @functools.wraps(attr)
                    def wrapper(*args, **kwargs):
                        return attr(*args, **kwargs)

                    return wrapper
                return attr
            raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")

        # 应用新的方法
        cls.__init__ = new_init
        cls.__getattr__ = __getattr__

        return cls

    return decorator
