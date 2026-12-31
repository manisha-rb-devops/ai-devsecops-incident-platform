
def analyze_incident(description: str):

    text = description.lower()

    # Rule 1: High CPU utilization
    if "cpu" in text and ("high" in text or "utilization" in text):
        return {
            "detected_issue": "High CPU utilization",
            "possible_root_cause": "The application may be consuming excessive CPU resources due to heavy workloads, inefficient code, or increased traffic.",
            "severity": "High",
            "recommended_actions": [
                "Check CPU usage using kubectl top pods.",
                "Inspect pod CPU limits and requests.",
                "Review application logs for unusual activity.",
                "Scale the deployment if required."
            ]
        }

    # Rule 2: High memory utilization
    elif "memory" in text or "oomkilled" in text:
        return {
            "detected_issue": "High memory utilization",
            "possible_root_cause": "The application may be experiencing memory pressure or a memory leak.",
            "severity": "High",
            "recommended_actions": [
                "Check memory usage using kubectl top pods.",
                "Inspect pod events using kubectl describe pod.",
                "Review container memory limits.",
                "Investigate possible memory leaks."
            ]
        }

    # Rule 3: Kubernetes pod crash
    elif "crashloopbackoff" in text or "pod crash" in text:
        return {
            "detected_issue": "Kubernetes pod crash",
            "possible_root_cause": "The container may be repeatedly failing during startup or runtime.",
            "severity": "High",
            "recommended_actions": [
                "Check pod status using kubectl get pods.",
                "Inspect logs using kubectl logs.",
                "Review pod events using kubectl describe pod.",
                "Verify application configuration and dependencies."
            ]
        }

    # Rule 4: Image pull failure
    elif "imagepullbackoff" in text:
        return {
            "detected_issue": "Container image pull failure",
            "possible_root_cause": "Kubernetes may be unable to retrieve the required container image.",
            "severity": "Medium",
            "recommended_actions": [
                "Check the image name and tag.",
                "Verify registry connectivity.",
                "Check image pull secrets.",
                "Review pod events."
            ]
        }

    # Default rule
    else:
        return {
            "detected_issue": "Unknown application incident",
            "possible_root_cause": "The provided incident description does not match the current diagnostic rules.",
            "severity": "Undetermined",
            "recommended_actions": [
                "Check application logs.",
                "Inspect Kubernetes pod and deployment status.",
                "Review monitoring metrics.",
                "Investigate recent application changes."
            ]
        }
