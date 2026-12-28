def main():
 import subprocess
 print(subprocess.check_output(("ps","-eo","comm,rss --sort=-rss"),text=True).splitlines().__getitem__(slice(0,8)))
if __name__=="__main__": main()
