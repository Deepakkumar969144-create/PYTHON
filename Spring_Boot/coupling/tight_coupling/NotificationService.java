package Spring_Boot.coupling.tight_coupling;

public class NotificationService {
    public void send(String message){
        // sms 
        System.out.println("Notiification: " + message);
        
    }
}
