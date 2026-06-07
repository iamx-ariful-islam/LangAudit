import java.io.ObjectInputStream;
import java.io.FileInputStream;
import java.sql.DriverManager;
import java.sql.Statement;

public class TestVuln {
    public static void main(String[] args) throws Exception {
        String userInput = args[0];

        // ❌ Command Injection
        Runtime.getRuntime().exec(userInput);

        // ❌ SQL Injection Vector
        Statement stmt = DriverManager.getConnection("jdbc:mysql://localhost/db", "root", "").createStatement();
        stmt.execute("SELECT * FROM users WHERE id = '" + userInput + "'");

        // ❌ Insecure Deserialization
        ObjectInputStream ois = new ObjectInputStream(new FileInputStream("object.ser"));
        Object obj = ois.readObject();
    }
}
