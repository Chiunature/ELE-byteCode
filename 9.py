
task0_finished = False

xRound = 0
yRound = 0
Brigntenss= 0
 
def task2():
    global xRound
    global yRound
    global Brigntenss
    _matrix.clear()
    while True:
        xRound = _random.randint(0,7)
        yRound = _random.randint(0,9)
        Brigntenss = _random.randint(0,100)
        _matrix.set_pixel_brightness(xRound,yRound,Brigntenss)
        _os.sleep_s(0.01)

def task3():
    _motor.pair(0,4)
    while True:
        _motor.mov_yaw_angle(90)
        _motor.mov_yaw_angle(-90)
        _os.sleep_s(1)

 
_thread.start_new_thread(task2, ())
_thread.start_new_thread(task3, ()) 
while not task0_finished:
    _os.sleep_s(0.1)
