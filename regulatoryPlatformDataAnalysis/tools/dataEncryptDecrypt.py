# -*- coding: utf-8 -*-
import base64
from gmssl.sm4 import CryptSM4, SM4_ENCRYPT, SM4_DECRYPT

class SM4EncryptDecrypt:
    @classmethod
    def sm4_encrypt(cls,data_str: str, key_str: str) -> str:
        """
        SM4加密（适配前端逻辑）
        :param data_str: 待加密的明文字符串（如JSON字符串）
        :param key_str: 密钥字符串，必须为16个ASCII字符
        :return: Base64编码后的密文（实际是对密文的hex字符串进行Base64）
        """
        # 密钥和明文转字节（UTF-8）
        key = key_str.encode('utf-8')
        data = data_str.encode('utf-8')

        # 初始化SM4加密器（ECB模式）
        crypt_sm4 = CryptSM4()
        crypt_sm4.set_key(key, SM4_ENCRYPT)

        # 执行加密，自动填充PKCS#7
        ciphertext = crypt_sm4.crypt_ecb(data)  # bytes

        # 将密文转为十六进制字符串
        hex_str = ciphertext.hex()

        # 将十六进制字符串视为普通字符串，进行Base64编码
        # 先编码为UTF-8字节（实际是ASCII），再Base64
        hex_bytes = hex_str.encode('utf-8')
        b64_result = base64.b64encode(hex_bytes).decode('utf-8')
        return b64_result

    @classmethod
    def sm4_decrypt(cls,b64_str: str, key_str: str) -> str:
        """
        SM4解密（适配前端逻辑）
        :param b64_str: Base64编码的密文
        :param key_str: 密钥字符串，必须为16个ASCII字符
        :return: 明文字符串
        """
        # Base64解码得到十六进制字符串的字节表示
        hex_bytes = base64.b64decode(b64_str)
        hex_str = hex_bytes.decode('utf-8')

        # 十六进制字符串转回原始密文字节
        ciphertext = bytes.fromhex(hex_str)

        # 密钥转字节
        key = key_str.encode('utf-8')

        # 初始化解密器（ECB模式）
        crypt_sm4 = CryptSM4()
        crypt_sm4.set_key(key, SM4_DECRYPT)

        # 解密，自动去除填充
        plaintext = crypt_sm4.crypt_ecb(ciphertext)  # bytes

        # 解码为字符串
        return plaintext.decode('utf-8')


# 示例用法
if __name__ == '__main__':
    KEY = "1024lab__1024lab"
    data = 'cbf123456.'  # 模拟前端object2string后的JSON

    encrypted = SM4EncryptDecrypt.sm4_encrypt(data, KEY)
    print("加密结果（Base64）:", encrypted)
    cryptStr = 'ZjE2YWNkZjc1Y2NhNGFiNzQxNjRiZmM3OGI5MmIwOGU='
    decrypted = SM4EncryptDecrypt.sm4_decrypt(cryptStr, KEY)
    print("解密结果:", decrypted)
    assert decrypted == data






















