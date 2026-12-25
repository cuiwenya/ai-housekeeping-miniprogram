const app = getApp();
Page({
  data: { emotionPass: null, neighborhoodScore: 0, cleanerId: 1, buildingUnit: 'A栋202' },
  onLoad() {
    this.checkEmotion();
    this.getCredit();
  },
  checkEmotion() {
    wx.chooseImage({
      count: 1,
      success: (res) => {
        wx.uploadFile({
          url: `${app.globalData.serverUrl}/api/cleaner/emotion_check`,
          filePath: res.tempFilePaths[0],
          name: 'face_image',
          formData: { cleaner_id: this.data.cleanerId },
          success: (resp) => {
            const data = JSON.parse(resp.data);
            this.setData({ emotionPass: data.pass });
            if (!data.pass) wx.showToast({ title: data.reason, icon: 'none' });
          }
        });
      }
    });
  },
  getCredit() {
    wx.request({
      url: `${app.globalData.serverUrl}/api/cleaner/neighborhood_credit`,
      data: { cleaner_id: this.data.cleanerId, building_unit: this.data.buildingUnit },
      success: (res) => this.setData({ neighborhoodScore: res.data.neighborhood_score })
    });
  }
});