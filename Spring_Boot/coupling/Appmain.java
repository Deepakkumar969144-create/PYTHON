package Spring_Boot.coupling;

import Spring_Boot.coupling.loose_coupling.EmailNotificationService;
import Spring_Boot.coupling.tight_coupling.NotificationService;
import Spring_Boot.coupling.tight_coupling.UserService;

import javax.management.Notification;

import Spring_Boot.*;
public class Appmain {
    public static void main(String[] args) {
        // TIGHY coupling 
        UserService userService = new UserService();
        userService.notifyUser("order place ");
        
        // loose coupling 
        Spring_Boot.coupling.loose_coupling.NotificationService emailService = new EmailNotificationService();
        Spring_Boot.coupling.loose_coupling.UserService userService1 = new Spring_Boot.coupling.loose_coupling.UserService(emailService);
        userService.notifyUser("Order");
        
        
    }
}
// tight coupling ka mtlab hai ki yek class duri class par kitni dependent hai 
    // aaagar java dependent hai to tight coupling hogi 
