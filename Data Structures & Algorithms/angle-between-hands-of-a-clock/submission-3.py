class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        h_angle = 0
        if hour == 12:
            h_angle = minutes * 0.5
        else:
            h_angle = ((hour*60) + minutes) * 0.5
        m_angle = minutes * 6
        angle = abs(h_angle - m_angle)
        if angle > 180:
            return 360 - angle
        return angle


