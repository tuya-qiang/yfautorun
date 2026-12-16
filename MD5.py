import os  
import hashlib  
  
# 字符替换规则  
replacements = {  
    'b': '+',  
    'd': '-',  
    '7': '~',  
    '1': 'x',  
    '8': 'q',  
    'e': ',',  
    '0': 'y',  
    'f': '/',  
    '2': '{',  
    '3': 'z',  
    '5': '|',  
    '9': 'p',  
    '4': '}', 
    '6': '',  
    'c': '*',  
    'a': '('  
}  
  
# 检测yfautorun.sh文件是否存在  
file_path = 'yfautorun.sh'  
if os.path.exists(file_path):  
    # 读取yfautorun.sh文件内容  
    with open(file_path, 'r', encoding='utf-8') as file:  
        content = file.read()  
      
    # 计算MD5值  
    md5_hash = hashlib.md5(content.encode('utf-8')).hexdigest()  
      
    # 将MD5值按规则进行转换  
    transformed_md5 = ''.join(replacements.get(char, char) for char in md5_hash)  
      
    # 写入yfautorun.txt文件  
    with open('yfautorun.txt', 'w', encoding='utf-8') as yf_file:  
        yf_file.write(transformed_md5)  
      
    # 改名yfautorun.txt为yfautorun.md5  
    os.rename('yfautorun.txt', 'yfautorun.md5')  
      
    print("处理完成。")  
else:  
    print("yfautorun.sh文件不存在。")  
  
# 脚本结束