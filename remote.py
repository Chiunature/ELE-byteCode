
task0_finished = False
xKey = 0
bKey = 0
yKey = 0
aKey = 0
Lduty = 0
Rduty = 0   
sduty1 = 0
sduty2 = 0
xRound = 0
yRound = 0
Brigntenss= 0
def task0():
    global xKey
    global bKey
    global yKey
    global aKey
    while True:
        _motor.stop_module(1,1)
        _motor.stop_module(5,1)
        _motor.set_duty(1,100)
        _motor.set_duty(5,100)
        xKey = _key.key_remote('X','press')
        bKey = _key.key_remote('B','press')
        yKey = _key.key_remote('Y','press')
        aKey = _key.key_remote('A','press')          
        if xKey==1:
            _motor.run_power(1,100)
        elif bKey==1:
            _motor.run_power(1,-100)
        else:
            _motor.stop(1)
        if yKey==1:
            _motor.run_power(5,100)
        elif aKey==1:
            _motor.run_power(5,-100) 
        else:
            _motor.stop(5)          
        _os.sleep_s(0.001)
def task1():
    global Lduty
    global Rduty
    global sduty1
    global sduty2
    _motor.pair(0,4)
    while True:
        _motor.mov_set_stop_module(1)
        Lduty = _key.key_remote('left','y')
        Rduty = _key.key_remote('right','x')
        if Lduty == 0 or Rduty == 0:
            _motor.mov_stop()
        else:
            Lduty-=5
            Rduty-=5
            if Lduty!=0 or Rduty!=0:
                sduty1 = Lduty + Rduty
                sduty2 = Lduty - Rduty
                _motor.mov_power(sduty1*20,sduty2*20)
            else:
                _motor.mov_stop()
        _os.sleep_s(0.001)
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
        
_thread.start_new_thread(task0, ())
_thread.start_new_thread(task1, ())
_thread.start_new_thread(task2, ())
 
while not task0_finished:
    _os.sleep_s(0.1)
