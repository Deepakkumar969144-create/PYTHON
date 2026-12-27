package Spring_Boot.coupling.loose_coupling;

//import Spring_Boot.coupling.tight_coupling.NotificationService;

public class UserService {
    
    private final NotificationService notificationService;

    public UserService(NotificationService notificationService){
        this.notificationService = notificationService;
    }

    public void notifyUser(String message ){
        notificationService.send(message);
        
    }
}

