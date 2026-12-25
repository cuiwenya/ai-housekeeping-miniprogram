const app = getApp();
Page({
  data: {
    markers: [],
    showCamera: false,
    tempImagePath: ''
  },
  openCamera() {
    this.setData({ showCamera: true });
  },
  takePhoto() {
    const ctx = wx.createCameraContext();
    ctx.takePhoto({
      quality: 'high',
      success: (res) => {
        this.setData({ tempImagePath: res.tempImagePath, showCamera: false });
        // 跳转到图片预览并标记（简化处理，直接添加模拟标记点）
        wx.showModal({
          title: '标记污渍',
          content: '请在图片上点击污渍位置（模拟）',
          success: (modalRes) => {
            if (modalRes.confirm) {
              this.data.markers.push({ x: 100, y: 200, desc: '污渍区域' });
              wx.showToast({ title: '已记录一个污渍点' });
            }
          }
        });
      }
    });
  },
  saveMarkers() {
    wx.request({
      url: `${app.globalData.serverUrl}/api/ar/mark`,
      method: 'POST',
      data: { user_id: app.globalData.userId, markers: this.data.markers },
      success: () => wx.showToast({ title: '已同步给保洁员' }),
      fail: () => wx.showToast({ title: '已保存本地标记' })
    });
  }
});