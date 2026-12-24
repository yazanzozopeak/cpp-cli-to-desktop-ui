"""Benign proof of an additive UI wrapper. Never invokes a shell."""
from __future__ import annotations
import argparse
import queue
import threading
import tkinter as tk
from tkinter import ttk
from pathlib import Path
from runner import Result, run_tool

class Desktop:
    def __init__(self, root: tk.Tk, executable: Path):
        self.root, self.executable = root, executable
        self.results: queue.Queue[Result] = queue.Queue()
        self.last_result: Result|None = None
        root.title('Desktop UI · CLI Bridge')
        root.geometry('650x420'); root.minsize(500,350)
        root.configure(bg='#0B2545')
        style=ttk.Style(root); style.theme_use('clam')
        style.configure('TFrame',background='#0B2545'); style.configure('TLabel',background='#0B2545',foreground='#F8FAFC')
        style.configure('Title.TLabel',font=('Sans',18,'bold')); style.configure('TButton',padding=8)
        frame=ttk.Frame(root,padding=20); frame.pack(fill='both',expand=True)
        frame.columnconfigure(1,weight=1); frame.rowconfigure(5,weight=1)
        ttk.Label(frame,text='CLI Bridge',style='Title.TLabel').grid(row=0,column=0,columnspan=2,sticky='w')
        ttk.Label(frame,text='A native desktop wrapper for an unchanged C++ executable.').grid(row=1,column=0,columnspan=2,sticky='w',pady=(4,20))
        ttk.Label(frame,text='Text').grid(row=2,column=0,sticky='w',padx=(0,12))
        self.text=ttk.Entry(frame); self.text.grid(row=2,column=1,sticky='ew'); self.text.insert(0,'مرحباً ZoZoPeak')
        ttk.Label(frame,text='Repeat').grid(row=3,column=0,sticky='w',pady=8)
        self.repeat=ttk.Combobox(frame,state='readonly',values=('1','2','3','4','5'),width=6); self.repeat.grid(row=3,column=1,sticky='w'); self.repeat.set('2')
        self.run=ttk.Button(frame,text='Run C++ tool',command=self.launch); self.run.grid(row=4,column=0,columnspan=2,sticky='ew',pady=(8,12))
        self.output=tk.Text(frame,wrap='word',height=8,bg='#F8FAFC',fg='#0B2545',font=('Sans',12),state='disabled'); self.output.grid(row=5,column=0,columnspan=2,sticky='nsew')
        self.status=tk.StringVar(value='Ready — local only'); ttk.Label(frame,textvariable=self.status).grid(row=6,column=0,columnspan=2,sticky='w',pady=(10,0))
        self.text.focus_set()
    def launch(self):
        if self.run.instate(['disabled']): return
        text, repeat=self.text.get(), self.repeat.get()
        self.last_result=None
        self.run.state(['disabled']); self.status.set('Running…')
        threading.Thread(target=lambda:self.results.put(run_tool(self.executable,text,repeat)), daemon=True).start()
        self.root.after(20,self.poll)
    def poll(self):
        try: result=self.results.get_nowait()
        except queue.Empty: self.root.after(20,self.poll); return
        self.last_result=result
        self.output.configure(state='normal');self.output.delete('1.0','end');self.output.insert('1.0',result.stdout if result.code==0 else result.stderr);self.output.configure(state='disabled')
        self.status.set(f'Exit {result.code} — '+('Success' if result.code==0 else 'Error'))
        self.run.state(['!disabled'])

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--executable',type=Path,required=True); args=ap.parse_args()
    root=tk.Tk(); Desktop(root,args.executable); root.mainloop()
if __name__=='__main__': main()
