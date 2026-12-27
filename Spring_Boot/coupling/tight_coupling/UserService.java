
package Spring_Boot.coupling.tight_coupling;
public class UserService {
    NotificationService notificationService = new NotificationService();
    public void notifyUser(String message ){
        notificationService.send("notification hello");
        
    }
}