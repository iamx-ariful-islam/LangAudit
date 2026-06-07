const exec = require('child_process').exec;
const fs = require('fs');

// Command Injection via Query Parameter
app.get('/run', (req, res) => {
    eval(req.query.code);
    exec(req.query.cmd);
});

// Path Traversal Vulnerability
fs.readFileSync(req.params.filepath);
