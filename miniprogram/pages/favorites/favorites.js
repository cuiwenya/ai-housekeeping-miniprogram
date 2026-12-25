const app = getApp();
Page({
  data: { list: [] },
  onShow() {
    wx.request({
      url: `${app.globalData.serverUrl}/api/favorites`,
      success: (res) => this.setData({ list: res.data }),
      fail: () => {
        const list = wx.getStorageSync('favorites') || [];
        this.setData({ list });
      }
    });
  },
  remove(e) { /* 调用删除接口 */ }
});