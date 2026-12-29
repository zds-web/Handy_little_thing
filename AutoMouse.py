from pynput import mouse,keyboard;
import sys,os,time;

#---------位置 时间延时---------
list_position = [];
list_delay = [];

time_new : float = None;

mouseController = mouse.Controller();
start = False;
execute = False;

# 按下s键开始记录点位及时间延时再次按下停止 w开始执行再次点击关闭执行 p键记录点位
def on_press(key: keyboard.KeyCode):
    global start,execute,time_new,list_delay,list_position;
    try:
        print(key.char);
        if(key.char == 's' and start == False):
            start = True;
            print('开始记录')
            time_new = time.time();
        
        elif(key.char == 's' and start == True):
            start = False;
            print("记录停止");
        
        if(key.char == 'p' and start == True):
            list_delay.append(time.time() - time_new);
            time_new = time.time();
            list_position.append(mouseController.position);
            print(list_position);
            print(list_delay);
        
        if(key.char == 'w' and start == False and execute == False):
            print('开始循环执行鼠标自动化');
            execute = True;
        
        elif(key.char == 'w' and start == False and execute == True):
            print('执行结束');
            execute = False;
    except:
        pass;

def executeProcessing():
    global execute,list_position,list_delay,mouseController;
    for position in range(len(list_position)):
        if(execute == True):
            time.sleep(list_delay[position]);
            mouseController.position = list_position[position];
            mouseController.click(mouse.Button.left);
        else:
            break;

boardListener = keyboard.Listener(on_press = on_press);
boardListener.start();

while True:
    time.sleep(0.01);
    if(execute == True):
        executeProcessing();
