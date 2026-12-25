Page({
  data: {
    burden: { kcal: 0, suggestion: '', max_duration_min: 0 },
    loading: true
  },
  onLoad() {
    this.getBurden();
  },
  getBurden() {
    wx.request({
      url: getApp().globalData.serverUrl + '/api/order/burden_evaluate',
      method: 'POST',
      data: { user_id: getApp().globalData.user_id },
      success: (res) => {
        this.setData({ burden: res.data, loading: false });
      },
      fail: () => {
        this.setData({ loading: false });
        wx.showToast({ title: '获取失败', icon: 'none' });
      }
    });
  }
});