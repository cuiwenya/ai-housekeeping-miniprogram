const app = getApp();
Page({
  data: { bestStart: '', bestEnd: '' },
  onLoad() {
    wx.request({
      url: `${app.globalData.serverUrl}/api/schedule/best_time`,
      method: 'POST',
      data: { user_id: app.globalData.userId, duration_minutes: 120 },
      success: (res) => this.setData({ bestStart: res.data.recommended_start, bestEnd: res.data.recommended_end })
    });
  }
});