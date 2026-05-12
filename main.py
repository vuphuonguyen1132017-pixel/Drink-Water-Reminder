import time
from plyer import notification

while True:
    print("Please sip some water!")
    notification.notify(title="Please drink some water",
                        message="Drink water and stay healthy!",)
                        
    
    time.sleep(3)              