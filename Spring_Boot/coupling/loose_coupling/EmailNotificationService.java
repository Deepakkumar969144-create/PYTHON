package Spring_Boot.coupling.loose_coupling;

public class EmailNotificationService implements NotificationService {
    @Override
    public void send(String message ){
        System.out.println("email : " + message);
        
    }
}
