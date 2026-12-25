Page({
  data: {
    members: [],
    bestStart: '',
    bestEnd: ''
  },
  onLoad() {
    this.loadSchedules();
  },
  loadSchedules() {
    // 模拟从后端获取作息数据，实际调用API
    wx.request({
      url: getApp().globalData.serverUrl + '/api/schedule/best_time',
      method: 'POST',
      data: { user_id: getApp().globalData.user_id, duration_minutes: 120 },
      success: (res) => {
        this.setData({
          bestStart: res.data.recommended_start,
          bestEnd: res.data.recommended_end
        });
      }
    });
  },
  addMember() {
    wx.navigateTo({
      url: '/pages/schedule/edit_member?mode=add'
    });
  }
});