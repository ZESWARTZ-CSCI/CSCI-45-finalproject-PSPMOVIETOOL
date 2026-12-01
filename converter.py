from pathlib import Path
import os
import platform
import re
import shutil



if __name__ == "__main__":
	print("Woah! Don't run me directly!")
	
def convertVideo(fName):
	global PSP
	PSP = False
	#fName = re.sub(r"\s+", "_", fName)
	os.system('ffmpeg -i "{0}" -y -vcodec libx264 -b:v 500k -vf scale=w=480:h=272:force_original_aspect_ratio=decrease -profile:v main -level:v 2.1 -x264-params ref=3:bframes=1 -acodec aac -b:a 128k -ac 2 -r 30 OUTPUT.mp4'.format(fName))
	
	print("\nFile converted\n")
	
	convFile = "OUTPUT.mp4"
	if os.path.isfile(convFile):
		print(fName)
		print(convFile)
		index = fName.find(".mp4")
		newName = fName[:index]
		print(newName)
		newName = newName + "_converted.mp4"
		print(newName)
		sep = '/'
		newName = newName.split(sep)[-1]
		print(newName)
		os.rename ("OUTPUT.mp4", newName)
		print("\nFilename sanitized\n")
	
	try:
        # FOR LINUX
		if platform.system() == "Linux":
			print("Is Linux")            
			pspName = '/media/disk/VIDEO'
			psPath = Path(pspName)
			if psPath.exists():
				doesItExist = pspName + "/" + newName
				if os.path.isfile(doesItExist):
					print("Overwriting")
					os.remove(doesItExist)
				PSP = True
				shutil.move(newName, psPath)
			else:
				print("Failed to find PSP filesystem. Converted file is in program folder. \n")
		
		# FOR WINDOWS
		if platform.system() == "Windows":
			print("Is Windows")
			# That's right we're gonna increment through EVERY POSSIBLE DISK DRIVE LETTER until it happens to match
			# the PSP filesystem. I hate Windows. I hate Windows. I hate Windows. I hate Windo
			diskChar = "D"
			while diskChar < '[':
				pspName = '{0}:\VIDEO'.format(diskChar)
				print ("Looking for", pspName)
				psPath = Path(pspName)
				if psPath.exists():
					doesItExist = pspName + "\\" + newName
					if os.path.isfile(doesItExist):
						print("Overwriting")
						os.remove(doesItExist)
					PSP = True
					shutil.move(newName, psPath)
					break
				else:
					diskChar = chr(ord(diskChar) + 1)
		
		print (PSP)
		return returnValue()
			
	except Exception as e:
		print ("except version:", e, "\n")
		PSP = False
		print("Failed to find PSP filesystem. Converted file is in program folder. \n")
		print (PSP)
		return returnValue()
	
def returnValue():
	return PSP
