import os
from datetime import datetime, timedelta

class Logger:
    defaultOptions={
        "clearDay":1,
        "logPath":"log"
    }
    
    def __init__(self,clearDay = 1,logPath='log'):
        self.defaultOptions['clearDay'] = clearDay
        self.defaultOptions['logPath'] = logPath
        self.createLogDir()
        self.clearLog()
        
    def createLogDir(self):
        os.makedirs(self.defaultOptions['logPath'],exist_ok = True)
        
    def getLogDir(self):
        today = datetime.now().strftime("%Y-%m-%d")
        return f"{self.defaultOptions['logPath']}/{today}.log"
    
    
    def __write__(self,level,message):
        dateStr = datetime.now()
        logDir = self.getLogDir()
        timestamp = dateStr.strftime("%H:%M:%S")
        logLine = f"{timestamp}:[{level}]-{message} \n"
        with open(logDir,'a',encoding="utf-8") as writeFunc:
            writeFunc.write(logLine)
            
    def clearLog(self):
        logDir = self.getLogDir()
        fileList = os.listdir(os.path.dirname(logDir))
        # 只保留当前日期的日志
        fileNames = map(lambda x:os.path.splitext(x)[0],fileList)
        fileNameList = list(fileNames)
        today = datetime.today().date()
        # 允许的最早时间
        valid_from = today - timedelta(days=self.defaultOptions['clearDay'])
        
        filtered_dates = [d for d in fileNameList if datetime.strptime(d, '%Y-%m-%d').date() < valid_from]
        for item in filtered_dates:
            filePath = f"{os.path.dirname(logDir)}/{item}.log"
            os.remove(filePath)
            
    def info(self,message):
        self.__write__('info', message)
        
    def warn(self,message):
        self.__write__('warn', message)
        
    def error(self,message):
        self.__write__('error', message)
        
        

    
                

            

