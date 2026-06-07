using System;
using System.Diagnostics;
using System.IO;

class Program {
    static void Main(string[] args) {
        string input = args[0];

        // ❌ Remote Code Execution via Process Generation
        Process.Start(input);

        // ❌ Dangerous Insecure Deserialization Architecture
        System.Runtime.Serialization.Formatters.Binary.BinaryFormatter formatter = new System.Runtime.Serialization.Formatters.Binary.BinaryFormatter();
        MemoryStream stream = new MemoryStream();
        formatter.Deserialize(stream);
    }
}
