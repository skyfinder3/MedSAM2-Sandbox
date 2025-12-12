import cv2
import os

os.chdir("/home/robin/MedSAM2")

vidcap = cv2.VideoCapture('data/custom_data/Robotic_Hysterectomy.mp4')
success,image = vidcap.read()
count = 0
print(success)
while success:
  if(4710>count>300):
    cv2.imwrite(f"data/custom_data/frame_by_frame/Robotic_Hysterectomy/Robotic_Hysterectomy_{(count - 300):04d}.jpg", image)     # save frame as JPEG file      
  success,image = vidcap.read()
  print('Read a new frame: ', success)
  count += 1


