class Optimizer:
    def optimize(self, activities, budget):
        max_activities = budget // 50
        return activities[:max_activities]