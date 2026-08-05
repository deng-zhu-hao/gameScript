import pyautogui
import cv2
import numpy as np
import time

# 按钮素材路径
btn_summon = "6.png"      # 点击召唤
btn_get = "7.png"          # 获得
btn_ok = "8.png"           # 确定
btn_collect = "9.png"      # 一键收纳

# 图像查找函数
def find_click(img_path, confidence=0.8):
    screen = pyautogui.screenshot()
    screen_gray = cv2.cvtColor(np.array(screen), cv2.COLOR_RGB2GRAY)
    template = cv2.imread(img_path,0)
    if template is None:
        print(f"找不到图片:{img_path}")
        return False
    h,w = template.shape
    res = cv2.matchTemplate(screen_gray,template,cv2.TM_CCOEFF_NORMED)
    loc = np.where(res >= confidence)
    points = list(zip(*loc[::-1]))
    if len(points) > 0:
        x,y = points[0]
        pyautogui.click(x+w/2,y+h/2)
        print(f"已点击 {img_path}")
        time.sleep(0.8)
        return True
    return False


if __name__ == "__main__":
    print("3秒之后开始运行脚本，请切到游戏窗口")
    time.sleep(3)
    try:
        while True:
            # 优先级顺序：召唤 → 获取奖励 → 确定 → 一键收纳
            find_click(btn_summon)
            find_click(btn_get)
            find_click(btn_ok)
            find_click(btn_collect)
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("脚本停止")