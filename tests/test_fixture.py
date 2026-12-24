import hashlib
import os
import pathlib
import subprocess
import sys
import tempfile
import time
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'fixtures'))
from runner import run_tool

class FixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.out=pathlib.Path(cls.temp.name)/'text_tool'
        cls.source=ROOT/'fixtures/text_tool.cpp';cls.before=hashlib.sha256(cls.source.read_bytes()).hexdigest()
        subprocess.run(['g++','-std=c++17','-Wall','-Wextra','-Werror',str(cls.source),'-o',str(cls.out)],check=True)
    @classmethod
    def tearDownClass(cls):
        assert hashlib.sha256(cls.source.read_bytes()).hexdigest()==cls.before, 'C++ fixture source changed'
        cls.temp.cleanup()
    def check_parity(self,text,repeat):
        cli=subprocess.run([str(self.out),'--text',text,'--repeat',repeat],capture_output=True,encoding='utf-8')
        result=run_tool(self.out,text,repeat)
        self.assertEqual((result.code,result.stdout,result.stderr),(cli.returncode,cli.stdout,cli.stderr))
    def test_ascii_parity(self):self.check_parity('hello','2')
    def test_arabic_utf8_parity(self):self.check_parity('مرحباً بالعالم — 42','3')
    def test_shell_literal(self):
        marker=pathlib.Path(self.temp.name)/'unexpected'
        payload=f'hello; touch {marker}; $(touch {marker}) & |'
        self.check_parity(payload,'1');self.assertFalse(marker.exists())
    def test_empty(self):self.assertEqual(run_tool(self.out,'','1').code,2)
    def test_repeat(self):self.assertEqual(run_tool(self.out,'hi','999').code,2)
    def test_size(self):self.assertEqual(run_tool(self.out,'أ'*4097,'1').code,2)
    def test_missing_executable(self):self.assertEqual(run_tool(self.out.with_name('absent'),'x','1').code,127)
    def test_nul(self):self.assertEqual(run_tool(self.out,'a\0b','1').code,2)
    def test_timeout(self):
        slow=pathlib.Path(self.temp.name)/'slow';slow.write_text(f'#!{sys.executable}\nimport time\ntime.sleep(3)\n');slow.chmod(0o700)
        self.assertEqual(run_tool(slow,'x','1',timeout=.05).code,124)
    @unittest.skipUnless(os.getenv('DISPLAY') or sys.platform in ('win32','darwin'),'No graphical display; GUI verification not performed')
    def test_real_widget_path(self):
        import tkinter as tk
        from desktop import Desktop
        root=tk.Tk()
        try:
            view=Desktop(root,self.out);root.update();view.text.delete(0,'end');view.text.insert(0,'مرحباً');view.repeat.set('2');view.run.invoke()
            end=time.monotonic()+5
            while view.last_result is None and time.monotonic()<end:root.update();time.sleep(.02)
            self.assertIsNotNone(view.last_result);self.assertEqual(view.last_result.code,0)
            self.assertEqual(view.output.get('1.0','end-1c'),'مرحباً\nمرحباً\n');self.assertFalse(view.run.instate(['disabled']))
            view.text.delete(0,'end');view.run.invoke();end=time.monotonic()+5
            while view.last_result is None and time.monotonic()<end:root.update();time.sleep(.02)
            self.assertIsNotNone(view.last_result);self.assertEqual(view.last_result.code,2);self.assertIn('Exit 2',view.status.get())
        finally:root.destroy()
if __name__=='__main__':unittest.main(verbosity=2)
