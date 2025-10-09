# TODO: insert robot code here
import wpilib
class MyRobot(wpilib.TimedRobot):
    def robotInit(self):
        self.table = wpilib.SmartDashboard
        self.controler = wpilib.XboxController(0)
        self.table.putString("output","autonomousInit")
    def autonomousInit(self):
        self.table.putString("output","autonomousInit")
    def autonomousExit(self):
        self.table.putString("output","autonomousExit")
    def autonomousPeriodic(self):
        self.table.putString("output","autonomousPeriodic")
        #print("autonomousPeriodic")
    def teleopInit(self):
        self.counter=0
        self.table.putString("output","tekopInit")
        #print("teleopInit")
    def teleopExit(self):
        self.table.putString("output","telopExit")
        #print("teleopExit")
    def teleopPeriodic(self):
        self.counter += 1
        if self.counter % 15 == 0:
            print("X equals:" + str(self.controler.getLeftX()))
            print("Y equals:" + str(self.controler.getLeftY()))
            print("A button pressed?" + str(self.controler.getAButton()))
            print("B button pressed?" + str(self.controler.getBButton()))
    def testInit(self):
        self.table.putString("output","testInit")
        #print("testInit")
    def testExit(self):
        self.table.putString("output","testExit")
        #print("testExit")
    def testPeriodic(self):
        self.table.putString("output","testperiodic")
       # print("testPeriodic")