import express from "express";
import path from "path";
import { createServer as createViteServer } from "vite";
import { GoogleGenAI } from "@google/genai";
import dotenv from "dotenv";

dotenv.config();

const app = express();
const PORT = 3000;

app.use(express.json());

// Initialize server-side Gemini client
const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  httpOptions: {
    headers: {
      'User-Agent': 'aistudio-build',
    }
  }
});

// Mock Database State in memory for persistent simulation within current deployment container
let mockUsers = [
  {
    id: "user-admin",
    username: "cyber_admin",
    email: "admin@cybercore.edu",
    role: "admin",
    points: 1200,
    progress: 85
  }
];

let mockLogs = [
  {
    id: "log-1",
    timestamp: "2026-07-03 21:05:12",
    action: "System Initialized",
    details: "Cyber Security Learning Platform launched successfully.",
    type: "success"
  },
  {
    id: "log-2",
    timestamp: "2026-07-03 21:06:44",
    action: "Auth Daemon Check",
    details: "RBAC security verification completed successfully.",
    type: "info"
  }
];

// API: Server Status / Health Check
app.get("/api/health", (req, res) => {
  res.json({ status: "healthy", timestamp: new Date().toISOString() });
});

// API: Get Activity Logs
app.get("/api/logs", (req, res) => {
  res.json(mockLogs);
});

// API: Add Activity Log
app.post("/api/logs", (req, res) => {
  const { action, details, type } = req.body;
  const newLog = {
    id: `log-${Date.now()}`,
    timestamp: new Date().toISOString().replace('T', ' ').substring(0, 19),
    action: action || "User Activity",
    details: details || "Custom transaction recorded",
    type: type || "info"
  };
  mockLogs.unshift(newLog);
  if (mockLogs.length > 50) mockLogs.pop(); // limit log list size
  res.json({ success: true, log: newLog });
});

// API: AI-Powered Explanations for Security Concepts
app.post("/api/gemini/explain", async (req, res) => {
  const { concept, context } = req.body;
  if (!concept) {
    return res.status(400).json({ error: "Concept name is required" });
  }

  try {
    const prompt = `You are a Cyber Security Expert and Senior Mentor.
Explain the following cyber security topic simply and concisely to a B.Tech engineering student.
Topic: ${concept}
Context details: ${context || 'General query'}

Structure your response with:
1. **Overview**: Brief conceptual summary.
2. **Real-world Threat Scenario**: How hackers exploit this.
3. **Primary Defensive Strategy / Code Fix**: Actionable remediation rule.

Keep the total explanation under 350 words, highly scannable, using clear bullet points.`;

    const response = await ai.models.generateContent({
      model: "gemini-3.5-flash",
      contents: prompt,
    });

    res.json({ text: response.text });
  } catch (error: any) {
    console.error("Gemini API Error:", error);
    res.status(500).json({ 
      error: "Failed to fetch response from Gemini API.",
      details: error.message 
    });
  }
});

// API: Lab Simulation Execution Engine
app.post("/api/labs/execute", (req, res) => {
  const { labId, payload, inputField } = req.body;

  if (!labId) {
    return res.status(400).json({ error: "Lab ID is required" });
  }

  // 1. SQL Injection simulation
  if (labId === 'lab-sqli') {
    const username = payload || '';
    const password = inputField || '';

    // Direct string concatenation simulation to demonstrate vulnerability
    const queryStr = `SELECT * FROM users WHERE user = '${username}' AND pass = '${password}'`;
    
    // Check for standard bypass characters like ' OR '1'='1 or variations
    const isBypass = username.toLowerCase().includes("' or '") || username.includes("' OR '") || 
                     username.includes("'or'") || password.toLowerCase().includes("' or '") ||
                     username.includes("'=") || username.includes("' OR 1=1") || username.includes("' or 1=1");

    if (isBypass) {
      return res.json({
        success: true,
        query: queryStr,
        output: "Database match found! Session token initialized for SuperAdmin.",
        flag: "FLAG{SQL_INJECTION_BYPASS_AUTHORIZED_904}",
        vulnerable: true
      });
    } else {
      return res.json({
        success: false,
        query: queryStr,
        output: "Authentication failed. Incorrect username or password syntax.",
        vulnerable: true
      });
    }
  }

  // 2. Reflected XSS simulation
  if (labId === 'lab-xss') {
    const search = payload || '';
    // Look for <script> tags or alert handlers
    const cleanSearch = search.toLowerCase();
    const hasScript = cleanSearch.includes("<script>") && cleanSearch.includes("</script>");
    const hasAlert = cleanSearch.includes("alert(") || cleanSearch.includes("onerror=") || cleanSearch.includes("onload=");

    if (hasScript || hasAlert) {
      return res.json({
        success: true,
        rawSearch: search,
        renderedHTML: `<h3>Search Results for: </h3>${search}`,
        alertTriggered: true,
        flag: "FLAG{REFLECTED_XSS_POPUP_SUCCESS_113}",
        vulnerable: true
      });
    } else {
      return res.json({
        success: false,
        rawSearch: search,
        renderedHTML: `<h3>Search Results for: </h3>&lt;h3&gt;${search.replace(/</g, "&lt;").replace(/>/g, "&gt;")}&lt;/h3&gt;`,
        alertTriggered: false,
        vulnerable: true
      });
    }
  }

  // 3. Command Injection simulation
  if (labId === 'lab-cmd') {
    const targetIp = payload || '';
    const executionChain = `ping -c 2 ${targetIp}`;
    
    // Detect typical shell injection tokens like ;, &, |
    const hasInjectedCommand = targetIp.includes(";") || targetIp.includes("|") || targetIp.includes("&") || targetIp.includes("`") || targetIp.includes("$(");
    
    if (hasInjectedCommand) {
      // Find the appended part after the separator
      const parts = targetIp.split(/[;&|]/);
      const commandPart = parts[1]?.trim() || 'whoami';

      let output = `PING 127.0.0.1 (127.0.0.1) 56(84) bytes of data.\n64 bytes from 127.0.0.1: icmp_seq=1 ttl=64 time=0.032 ms\n\n--- 127.0.0.1 ping statistics ---\n2 packets transmitted, 2 received, 0% packet loss\n\n`;
      
      let systemResult = "";
      if (commandPart.includes("whoami")) {
        systemResult = "www-data";
      } else if (commandPart.includes("cat") || commandPart.includes("flag")) {
        systemResult = "FLAG{SHELL_COMMAND_CHAINING_REVEALED_572}";
      } else if (commandPart.includes("ls")) {
        systemResult = "index.php  config.php  flags.txt  db_backup.sql";
      } else {
        systemResult = `Executing secondary system command: ${commandPart}\nAccess Granted: Shell session active.`;
      }

      return res.json({
        success: true,
        commandEvaluated: executionChain,
        output: output + `[Shell Fork stdout]\n$ ${commandPart}\n${systemResult}`,
        flag: systemResult.includes("FLAG") ? "FLAG{SHELL_COMMAND_CHAINING_REVEALED_572}" : null,
        vulnerable: true
      });
    } else {
      return res.json({
        success: false,
        commandEvaluated: executionChain,
        output: `PING ${targetIp} (${targetIp}) 56(84) bytes of data.\n64 bytes from ${targetIp}: icmp_seq=1 ttl=64 time=0.045 ms\n64 bytes from ${targetIp}: icmp_seq=2 ttl=64 time=0.052 ms\n\n--- ${targetIp} ping statistics ---\n2 packets transmitted, 2 received, 0% packet loss, time 1002ms`,
        vulnerable: true
      });
    }
  }

  res.status(400).json({ error: "Unknown lab ID scenario." });
});

// Vite middleware for development or serving frontend build files in production
if (process.env.NODE_ENV !== "production") {
  startVite();
} else {
  const distPath = path.join(process.cwd(), 'dist');
  app.use(express.static(distPath));
  app.get('*', (req, res) => {
    res.sendFile(path.join(distPath, 'index.html'));
  });
  app.listen(PORT, "0.0.0.0", () => {
    console.log(`Production server running on port ${PORT}`);
  });
}

async function startVite() {
  const vite = await createViteServer({
    server: { middlewareMode: true },
    appType: "spa",
  });
  app.use(vite.middlewares);
  app.listen(PORT, "0.0.0.0", () => {
    console.log(`Dev server running on http://localhost:${PORT}`);
  });
}
