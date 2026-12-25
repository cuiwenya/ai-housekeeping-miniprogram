const app = getApp();
Page({
  data: {
    id: null,
    name: '',
    phone: '',
    province: '',
    city: '',
    district: '',
    detail: '',
    isDefault: false
  },
  onLoad(options) {
    if (options.id) {
      // 加载地址详情（后端需提供 GET /api/address/:id）
      wx.request({
        url: `${app.globalData.serverUrl}/api/address/${options.id}`,
        success: (res) => this.setData(res.data)
      });
    }
  },
  onInput(e) {
    const field = e.currentTarget.dataset.field;
    this.setData({ [field]: e.detail.value });
  },
  toggleDefault() {
    this.setData({ isDefault: !this.data.isDefault });
  },
  save() {
    if (!this.data.name || !this.data.phone || !this.data.detail) {
      wx.showToast({ title: '请填写完整', icon: 'none' });
      return;
    }
    const method = this.data.id ? 'PUT' : 'POST';
    const url = this.data.id ? `${app.globalData.serverUrl}/api/address/${this.data.id}` : `${app.globalData.serverUrl}/api/address`;
    wx.request({
      url: url,
      method: method,
      data: this.data,
      success: () => wx.navigateBack()
    });
  }
});