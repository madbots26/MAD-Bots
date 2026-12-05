## Run 1 - Solves Leaf cutter, Humungus Fungus, Forest Elder and Window to the Past
## @author Anavi Sambaraju
## Team MadBots, 2026

import runloop
from hub import port
import motor_pair
import motor

async def main():
    # write your code here
    
    motor_pair.pair(motor_pair.PAIR_1, port.B, port.D)

    # move forwards until near window to the past for 900 %
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,900, 0, velocity=500)

    #turnsleft at window to the past for 150 %
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1, 150, -600, 600)

    #striaght forwards till reaches leaf cutter 800 %
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,800, 0, velocity=500)

    #turn right using motor B alligning with leaf cutter for 500 %
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1, 550, 550, 0)

    #drop right attatchment motor F
    await motor.run_for_degrees(port.F, 320, 500)

    #Move forwards solving leaf cutter for 500%
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,300, 0, velocity=100)

    #lift attatchment solving humungus fungus motor F
    await motor.run_for_degrees(port.F,-400, 1010)

    # move back enuogh to turn 
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-400, 0, velocity=400)

    # turn right with motor D
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1, 280, 300, 0)

    # drop left attatchment motor A
    await motor.run_for_degrees(port.A, -550, 600)

    #move frowards towards forest elder
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,730, 0, velocity=500)

    #lift up left attatchment solvingn part of forest elder motor A
    await motor.run_for_degrees(port.A, 290, 800)

    #drop left attachment so does not crash into tree
    await motor.run_for_degrees(port.A, -200, 800)

    # lift left attachment up more
    #await motor.run_for_degrees(port.A, 50, 400)

    # move back
    #await motor_pair.move_for_degrees(motor_pair.PAIR_1,-100, 0, velocity=300)

    #move back to align with window to the past
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-400, 0, velocity=300)

    # lift left attachment up
    await motor.run_for_degrees(port.A, 490, 800)

    #turn left backwards motor B
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1, 300, -410, 410)

    # move back motors b and d
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-600, 0, velocity=500)

    # lower left attachment down aligning with window to the past 
    await motor.run_for_degrees(port.A, -600, 600)

    #Turn left slightly to align with window to the past
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1, 80, -300, 300)

    #turn right for margin
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1, 30, 100, -100)
    
    #Lift Left attachment and drop[ again
    await motor.run_for_degrees(port.A, 200, 400)
    await motor.run_for_degrees(port.A, -100, 400)
   
    # Turn right again to aling straight back
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1, 65, 300, -300)

    # lift left attachment up 
    await motor.run_for_degrees(port.A, 500, 600)


    #come back home move back motors b and d
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-1000, 0, velocity=900)

    

runloop.run(main())
   
# ----

## Run 2 - Biocentric
## @Author - Dhriti Kolla
## Team MadBots, 2026
import runloop
from hub import port
import runloop
import motor_pair
import motor

async def main():
    
    # write your code here
    motor_pair.pair(motor_pair.PAIR_1, port.B, port.D)

    # moveing forward
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,680, 0, velocity=500)

    # drop down right side attachment
    await motor.run_for_degrees(port.F,400,500)

    # pick up left side attachment
    await motor.run_for_degrees(port.A,300,400)

    #drop left side attachment
    await motor.run_for_degrees(port.A,-250,400)

    # moving backwards
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-200,0,velocity=800)

  # lift up right side attachment
    await motor.run_for_degrees(port.F,-400,500)

    # moving backwards
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-800,0,velocity=800)



runloop.run(main())

#----

## Run 3 - Keystone Species
## @author: Dhriti Kolla
## Team MADBots, 2026

import runloop
from hub import port
import motor_pair
import motor

async def main():
    # write your code here

    motor_pair.pair(motor_pair.PAIR_1, port.B, port.D)

    # moveing forward
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,1400, 0, velocity=600)
    # Turning slightly right
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1,60,500,-500)
    # Moving forward
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,500,0,velocity=500)
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1,200,500,-500)
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,250,0)

    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-30,0)


    await motor.run_for_degrees(port.F,400,200)
    await motor.run_for_degrees(port.F,-400,200)
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-40,0)
    await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1,500,-500,0)

    await motor_pair.move_for_degrees(motor_pair.PAIR_1,1900,-1,velocity=1000)


runloop.run(main())

# ------

#Run 4 - Exploding Seeds - Mission 4 - Left side run
#Coder(s) Mansi
#Team MADBots, 2026
from hub import port
import runloop
import motor
import motor_pair

async def main():
    motor_pair.pair(motor_pair.PAIR_1, port.B, port.D)

#Move forward
    await motor_pair.move_for_degrees(motor_pair.PAIR_1, 780, 0, velocity = 500)

#Lift right attatchment
    await motor.run_for_degrees(port.F, -150, 300)

#Move backwards while lifting attachment
    await motor_pair.move_for_degrees(motor_pair.PAIR_1, -80, 0, velocity = 100)

#Lift attatchment more
    await motor.run_for_degrees(port.F, -200, 500)

#Return to home base
    await motor_pair.move_for_degrees(motor_pair.PAIR_1,-720, 0, velocity = 1067)


runloop.run(main())

#----

## Run 5 - Drone
## @Author - Aadya Pandranki
## Team MadBots, 2026

from hub import light_matrix, port
from motor import velocity
import runloop
import motor_pair
import motor

async def main():
    # write your code here
# await light_matrix.write("Hi!")
    motor_pair.pair(motor_pair.PAIR_1,port.B,port.D)

    await motor_pair.move_for_degrees(
        motor_pair.PAIR_1,1450,0,velocity=1000)
    await motor_pair.move_for_degrees(
        motor_pair.PAIR_1,1450,0,velocity=-1000)

    #await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1,800,-250,250)
   # await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1,200,-1000,1000)

   
runloop.run(main())
