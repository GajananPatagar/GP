class ProjectCloner:

    def clone(self, pattern, count=1):
        new_steps = []

        for i in range(count):
            for step in pattern["steps"]:
                new_steps.append(step.replace("robot", f"robot_{i+1}"))

        return new_steps
