const app = getApp();
Page({
  data: { risk: '', suggestion: '' },
  takePhoto() {
    wx.chooseImage({
      sourceType: ['camera'],
      success: (res) => {
        wx.uploadFile({
          url: `${app.globalData.serverUrl}/api/house/wear_predict`,
          filePath: res.tempFilePaths[0],
          name: 'current_image',
          formData: { location: '窗台胶条' },
          success: (resp) => {
            const data = JSON.parse(resp.data);
            this.setData({ risk: data.risk, suggestion: data.suggestion });
          }
        });
      }
    });
  }
});