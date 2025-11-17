def evaluate_rules(rules, traffic):
    src_ip = traffic.get("source")
    dst_port = traffic.get("port")
    proto = traffic.get("protocol")

    for rule in rules:
        rule_ip = rule["src"]
        rule_port = rule["port"]
        rule_proto = rule["proto"]
        rule_action = rule["action"]

        if (rule_ip in ["*", src_ip]) and \
           (rule_port in ["*", dst_port]) and \
           (rule_proto in ["*", proto]):

            return {
                "status": rule_action.upper(),
                "matched_rule": rule
            }

    return {"status": "ALLOW", "matched_rule": None}
