import unittest,tempfile
from datetime import datetime,timedelta
from engine import *
class TestGame(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.g=Game(Path(temp.name)/'game.json')
        self.g.d.update(enabled=True,times=schedule(['05:00','12:00','15:00','17:00','19:00']))
        self.start=datetime(2026,12,21,15)
    def run_to(self,start,end,last):
        for i in range(start,end+1):
            self.g.tick(self.start+timedelta(seconds=i),i,i-last,0,0)
    def test_once(self):
        self.run_to(0,899,0)
        self.assertEqual(self.g.xp,0)
        self.run_to(900,900,0)
        self.assertEqual(self.g.xp,25)
        self.g=Game(self.g.path)
        self.run_to(901,1900,901)
        self.assertEqual(self.g.xp,25)
    def test_movement(self):
        self.run_to(0,895,0)
        self.run_to(896,1795,896)
        self.assertEqual(self.g.xp,0)
        self.run_to(1796,1796,896)
        self.assertEqual(self.g.xp,25)
    def test_idle(self):
        self.run_to(0,8400,0)
        self.assertEqual(self.g.xp,25)
        self.run_to(8401,9301,8401)
        self.assertEqual(self.g.xp,50)
    def test_prior(self):
        self.run_to(-600,899,-600)
        self.assertEqual(self.g.xp,0)
    def test_sleep(self):
        self.run_to(0,600,0)
        self.run_to(1200,2400,0)
        self.assertEqual(self.g.xp,0)
    def test_night(self):
        self.start=self.start.replace(hour=23,minute=51)
        self.run_to(0,1000,0)
        self.assertEqual(self.g.d['claims'],['2026-12-21 Isha'])
    def test_off(self):
        self.g.d['enabled']=False
        self.run_to(0,1000,0)
        self.g.tick(self.start,1001,0,400,100)
        self.assertEqual(level(self.g.xp),(2,0,1000))
        self.assertEqual(level(1499),(2,999,1000))
        self.assertEqual(level(1500),(3,0,1500))
    def test_invalid(self):
        with self.assertRaises(ValueError): schedule(['05:00']*5)
if __name__=='__main__':unittest.main()
