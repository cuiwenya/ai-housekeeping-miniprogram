const app = getApp();
Page({
  data: { list: [] },
  onShow() {
    wx.request({
      url: `${app.globalData.serverUrl}/api/addresses`,
      success: (res) => this.setData({ list: res.data }),
      fail: () => {
        const list = wx.getStorageSync('addressList') || [];
        this.setData({ list });
      }
    });
  },
  add() { wx.navigateTo({ url: '/pages/address_edit/address_edit' }); },
  edit(e) { const id = e.currentTarget.dataset.id; wx.navigateTo({ url: `/pages/address_edit/address_edit?id=${id}` }); },
  setDefault(e) { /* 类似之前 */ },
  delete(e) { /* 类似之前 */ }
});