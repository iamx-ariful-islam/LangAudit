<?php
// Command Injection & Remote Code Execution
$cmd = $_GET['cmd'];
system($cmd);
exec($cmd);

// File Inclusion Vulnerability
include($_POST['page']);

// Insecure Deserialization
unserialize($_COOKIE['session']);
?>
