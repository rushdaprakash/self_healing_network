from flask import Flask, jsonify
import random
from rl_agent import RLAgent
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
agent = RLAgent()

@app.route('/data')
def data():
    packet_rate = random.randint(10, 100)

    state = agent.get_state(packet_rate)
    action = agent.choose_action(state)

    alerts = []
    actions = []
    decision = action

    # Reward logic
    if state == "HIGH" and action == "BLOCK":
        reward = 10
        alerts.append("🚨 Attack detected and blocked")
        actions.append("Blocked malicious IP")

    elif state == "LOW" and action == "BLOCK":
        reward = -5
        alerts.append("⚠️ False positive")

    else:
        reward = 1

    next_state = agent.get_state(random.randint(10, 100))
    agent.update(state, action, reward, next_state)

    return jsonify({
        "packet_rate": packet_rate,
        "alerts": alerts,
        "decision": decision,
        "actions": actions
    })

if __name__ == '__main__':
    app.run(debug=True)