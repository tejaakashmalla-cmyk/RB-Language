const vscode = require("vscode");
const path = require("path");
const fs = require("fs");

let rbTerminal;

function quotePowerShell(value) {
    return "'" + String(value).replace(/'/g, "''") + "'";
}

function resolveRbExecutable(context) {
    const bundledPath = context.asAbsolutePath(
        path.join("bin", "run.exe")
    );

    if (!fs.existsSync(bundledPath)) {
        throw new Error(
            "Bundled RB runtime not found: " + bundledPath
        );
    }

    return bundledPath;
}

async function executeRb(context, mode) {
    const editor = vscode.window.activeTextEditor;

    if (!editor) {
        vscode.window.showWarningMessage(
            "RB Language: Open an RB file first."
        );
        return;
    }

    const document = editor.document;

    if (!(await document.save())) {
        return;
    }

    const filePath = document.uri.fsPath;

    if (path.extname(filePath).toLowerCase() !== ".rbl") {
        vscode.window.showWarningMessage(
            "RB Language: Open a .rbl file."
        );
        return;
    }

    let executable;

    try {
        executable = resolveRbExecutable(context);
    } catch (error) {
        vscode.window.showErrorMessage(error.message);
        return;
    }

    if (
        !rbTerminal ||
        !vscode.window.terminals.includes(rbTerminal)
    ) {
        rbTerminal = vscode.window.createTerminal({
            name: "RB Language"
        });
    }

    rbTerminal.show();

    const action = mode === "check"
        ? `check ${quotePowerShell(filePath)}`
        : quotePowerShell(filePath);

    const command =
        `Write-Host ${quotePowerShell("RB executable selected: " + executable)}; ` +
        `& ${quotePowerShell(executable)} ${action}`;

    rbTerminal.sendText(command, true);
}

function activate(context) {
    context.subscriptions.push(
        vscode.commands.registerCommand(
            "rb.runCurrentFile",
            () => executeRb(context, "run")
        ),
        vscode.commands.registerCommand(
            "rb.checkCurrentFile",
            () => executeRb(context, "check")
        )
    );
}

function deactivate() {
    rbTerminal = undefined;
}

module.exports = {
    activate,
    deactivate
};
