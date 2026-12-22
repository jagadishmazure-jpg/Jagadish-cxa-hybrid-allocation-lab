def allocate(risk, empathy, confidence):
    if risk=='high' or empathy: return 'human'
    return 'ai' if confidence>=0.9 else 'approve'
