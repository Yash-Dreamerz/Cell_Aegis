import plyer

# Notification function

def notify(heading,sms,timeup):

    notifications = plyer.notification
    notifications.notify(title = heading, message = sms, timeout = timeup)